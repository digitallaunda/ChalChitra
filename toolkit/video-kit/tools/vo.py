#!/usr/bin/env python3
"""ChalChitra voiceover: one script file -> vo/l1.wav ... vo/lN.wav, three engines (all free, local).

  vo.py hindi   source/vo.txt vo/      Edge hi-IN-MadhurNeural +10%, no FX (the user's pick, 2026-11-29: the v1 voice)
  vo.py hindi-cb source/vo.txt vo/     Chatterbox Multilingual, language hi   (needs ~/.venvs/tts; alternative)
  vo.py english source/vo.txt vo/      Chatterbox Multilingual, language en   (needs ~/.venvs/tts)
  vo.py ip      source/vo.txt vo/      the voice locked in the IP's ip.json / project's brand.json (default for IP videos)
  vo.py record  source/vo.txt vo/ --take my_take.m4a   a human recording, split per line (no model)

Script file: one beat per line (blank lines and lines starting with # are ignored).
  Pause marks inside a line: " | " = 0.22 s, " || " = 0.55 s (KB 14). Lexicon: lexicon/hinglish.tsv (--lexicon to apply).
Recording: read the lines in order and stay silent for 2 full seconds between lines (a pause inside a line must stay under 1 s); the N-1 longest pauses become the cuts.
Every output gets the voice finishing chain (EQ + de-ess + compression + loudnorm -16 LUFS), like say.sh.
Run with ~/.venvs/tts/bin/python (engines hindi/english) or any python with numpy+soundfile (record)."""
import sys, os, re, json, argparse, subprocess, tempfile, time
import numpy as np, soundfile as sf

HERE = os.path.dirname(os.path.abspath(__file__))
VFX = ("highpass=f=80,equalizer=f=220:t=q:w=1:g=1.5,equalizer=f=3500:t=q:w=1.2:g=2.5,deesser=i=0.3,"
       "acompressor=threshold=-18dB:ratio=3.2:attack=15:release=120:makeup=3.5dB,loudnorm=I=-16:TP=-1.5:LRA=7")
TRIM = ("silenceremove=start_periods=1:start_threshold=-55dB:start_silence=0.06,areverse,"
        "silenceremove=start_periods=1:start_threshold=-55dB:start_silence=0.08,areverse")
# Engine defaults. cfg_weight lower = slower, more deliberate; exaggeration higher = more energetic/faster.
EDGE = {'hindi': dict(voice='hi-IN-MadhurNeural', rate='+10%', fx='0')}
ENGINES = {
    'hindi-cb': dict(lang='hi', cfg_weight=0.3, exaggeration=0.35, tempo=1.0),
    'english': dict(lang='en', cfg_weight=0.4, exaggeration=0.45, tempo=1.0),
}

def read_script(path):
    return [l.strip() for l in open(path, encoding='utf-8') if l.strip() and not l.lstrip().startswith('#')]

def chunks(line, use_lex):
    out = json.loads(subprocess.run([sys.executable, os.path.join(HERE, 'vo_prep.py'), line], capture_output=True, text=True, check=True).stdout)
    if not use_lex:   # vo_prep applies the lexicon; re-split the raw text to keep the original words
        raw = [p.strip() for p in re.split(r'\s*\|\|?\s*', line) if p.strip()]
        for c, r in zip(out, raw): c['text'] = r
    return out

def ff(args):
    subprocess.run(['ffmpeg', '-v', 'error', '-y', *args], check=True)

def finish(parts, sr, out_wav, tempo=1.0):
    """parts: list of (audio float32 mono, pause_after_s). Trim each, join with exact silence, tempo, FX."""
    with tempfile.TemporaryDirectory() as td:
        lst = []
        for i, (a, p) in enumerate(parts):
            raw, cut = f'{td}/r{i}.wav', f'{td}/c{i}.wav'
            sf.write(raw, a.astype(np.float32), sr); ff(['-i', raw, '-af', TRIM, '-ar', '44100', '-ac', '1', cut]); lst.append(cut)
            if p > 0:
                sil = f'{td}/s{i}.wav'; ff(['-f', 'lavfi', '-i', 'anullsrc=r=44100:cl=mono', '-t', str(p), sil]); lst.append(sil)
        open(f'{td}/list.txt', 'w').write(''.join(f"file '{x}'\n" for x in lst))
        af = (f'atempo={tempo},' if abs(tempo - 1) > 1e-3 else '') + VFX
        ff(['-f', 'concat', '-safe', '0', '-i', f'{td}/list.txt', '-af', af, '-ar', '44100', out_wav])
    d = float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', out_wav], capture_output=True, text=True).stdout)
    return d

def edge(engine, lines, outdir, only=None):
    cfg = EDGE[engine]
    for n, line in enumerate(lines, 1):
        if only and n not in only: continue
        subprocess.run([os.path.join(HERE, 'say.sh'), os.path.join(outdir, f'l{n}.wav'), cfg['voice'], line, cfg.get('hook_rate', cfg['rate']) if n == 1 else cfg['rate']],   # line 1 is the hook: voiced at the rate it was measured at
                       check=True, env={**os.environ, 'FX': cfg['fx']})

def tts(engine, lines, outdir, use_lex, seed, only=None):
    import torch
    from chatterbox.mtl_tts import ChatterboxMultilingualTTS
    cfg = ENGINES[engine]
    m = ChatterboxMultilingualTTS.from_pretrained(device='mps' if torch.backends.mps.is_available() else 'cpu')
    for n, line in enumerate(lines, 1):
        if only and n not in only: continue
        parts = []
        for c in chunks(line, use_lex):
            words = len(c['text'].split())
            limit = words * 0.75 + 2.0          # guard: Chatterbox sometimes adds invented words at the end
            best = None
            for attempt in range(5):
                torch.manual_seed(seed + attempt)
                a = m.generate(c['text'], language_id=cfg['lang'], cfg_weight=cfg['cfg_weight'], exaggeration=cfg['exaggeration']).squeeze().cpu().numpy()
                if best is None or len(a) < len(best): best = a
                if len(a) / m.sr <= limit: break
                print(f'  l{n}: chunk too long ({len(a)/m.sr:.1f}s > {limit:.1f}s), retry {attempt+1}', flush=True)
            if len(best) / m.sr > limit:
                print(f'  CHECK l{n}: still {len(best)/m.sr:.1f}s for "{c["text"][:40]}" (invented words likely). Rephrase/lengthen the line or use --only {n} --seed <n>', flush=True)
            parts.append((best, c['pause_after']))
        d = finish(parts, m.sr, os.path.join(outdir, f'l{n}.wav'), cfg['tempo'])
        print(f'{outdir}/l{n}.wav  {d:.2f}s  ({len(line.split())} words, {len(line.split())/d*60:.0f} wpm)', flush=True)

def record(take, lines, outdir, min_gap):
    """Split one human take into len(lines) pieces at the longest pauses."""
    with tempfile.TemporaryDirectory() as td:
        clean = f'{td}/clean.wav'
        ff(['-i', take, '-af', 'highpass=f=70,afftdn=nf=-25', '-ar', '44100', '-ac', '1', clean])
        y, sr = sf.read(clean)
        hop = int(sr * 0.02); rms = np.sqrt(np.convolve(y ** 2, np.ones(hop) / hop, 'same'))[::hop]
        db = 20 * np.log10(rms + 1e-9); quiet = db < (np.percentile(db, 95) - 35)
        gaps, i = [], 0
        while i < len(quiet):
            if quiet[i]:
                j = i
                while j < len(quiet) and quiet[j]: j += 1
                if (j - i) * 0.02 >= min_gap and i > 0 and j < len(quiet): gaps.append(((j - i) * 0.02, (i + j) / 2 * 0.02))
                i = j
            else: i += 1
        need = len(lines) - 1
        if len(gaps) < need:
            sys.exit(f'Found {len(gaps)} pauses >= {min_gap}s but need {need}. Re-record with a clear pause between lines, or lower --min-gap.')
        cuts = sorted(t for _, t in sorted(gaps, reverse=True)[:need])
        edges = [0.0, *cuts, len(y) / sr]
        for n in range(1, len(lines) + 1):
            a = y[int(edges[n - 1] * sr):int(edges[n] * sr)]
            d = finish([(a, 0.0)], sr, os.path.join(outdir, f'l{n}.wav'))
            print(f'{outdir}/l{n}.wav  {d:.2f}s  <- "{lines[n-1][:50]}"', flush=True)
        print('Check each file against its line (words.sh). If a cut is wrong, re-record that line alone and replace the file.')

if __name__ == '__main__':
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('engine', choices=['ip', 'hindi', 'hindi-cb', 'english', 'record'])
    ap.add_argument('script'); ap.add_argument('outdir')
    ap.add_argument('--take', help='recording file for engine=record (wav/m4a/mp3)')
    ap.add_argument('--lexicon', action='store_true', help='apply lexicon/hinglish.tsv respellings (TTS engines)')
    ap.add_argument('--seed', type=int, default=7)
    ap.add_argument('--only', help='comma list of line numbers to (re)generate, e.g. 2,5')
    ap.add_argument('--min-gap', type=float, default=0.6, help='record: minimum pause length counted as a line break')
    a = ap.parse_args()
    os.makedirs(a.outdir, exist_ok=True); lines = read_script(a.script)
    if a.engine == 'ip':      # voice locked by the IP (ip.json overrides the project's brand.json)
        v = json.loads(subprocess.run(['python3', os.path.join(HERE, 'brand.py'), 'get', a.outdir, 'voice']   # the system python: brand.py needs 3.12+, this venv is 3.11
                                     , capture_output=True, text=True).stdout or '{}')
        if not v: sys.exit('no ip.json / voice found above ' + a.outdir)
        if v['engine'] == 'edge':
            EDGE['ip'] = dict(voice=v['voice'], rate=v.get('rate', '+0%'), fx=str(v.get('fx', 0)), **({'hook_rate': v['hook_rate']} if v.get('hook_rate') else {}))
        elif v['engine'] == 'chatterbox':
            ENGINES['ip'] = dict(lang=v.get('lang', 'en'), cfg_weight=v.get('cfg_weight', 0.4), exaggeration=v.get('exaggeration', 0.45), tempo=1.0)
        elif v['engine'] == 'record':
            a.engine = 'record'
        print(f"IP voice: {v}", flush=True)
    if a.engine == 'record':
        if not a.take: sys.exit('--take <file> is required for engine=record')
        record(a.take, lines, a.outdir, a.min_gap)
    elif a.engine in EDGE:
        edge(a.engine, lines, a.outdir, {int(x) for x in a.only.split(',')} if a.only else None)
    else:
        tts(a.engine, lines, a.outdir, a.lexicon, a.seed, {int(x) for x in a.only.split(',')} if a.only else None)
