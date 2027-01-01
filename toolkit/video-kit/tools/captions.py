#!/usr/bin/env python3
"""Word-accurate caption timing for one video.   ~/.venvs/whisper/bin/python captions.py <video_dir> [--lang hi|en]
Reads source/vo.txt (one VO line per beat; " | " marks are also the caption breaks) and vo/l1.wav..., listens to each wav with Whisper
(word timestamps) and writes source/captions.json:  {"CAP": ["phrase|phrase", ...], "CAPT": [[start, end] per phrase, per line (seconds inside the line)]}
In film.html:  IP.captions(CAP, S, LEN, CAPT)   (without CAPT the old estimate by text length is used).
Caption text is taken from the script (vo.txt), never from what Whisper heard. If the spoken spelling is not what should be read
("twelve hundred" vs "1200", Devanagari vs Roman), write the display version in source/cap.txt, one line per VO line; the user sees it in the review form.
Phrases break at sentence ends, then commas; anything still longer than 5 words is split evenly, so no caption holds more than one short thought."""
import sys, os, re, json
V = os.path.abspath(sys.argv[1]); lang = sys.argv[sys.argv.index('--lang') + 1] if '--lang' in sys.argv else 'hi'
rl = lambda f: [l.strip() for l in open(os.path.join(V, 'source', f), encoding='utf-8') if l.strip() and not l.startswith('#')] if os.path.isfile(os.path.join(V, 'source', f)) else []
vo = rl('vo.txt'); lines = rl('cap.txt') or vo      # cap.txt (optional) = the same lines as they should be READ: digits, display spelling
if len(lines) != len(vo): sys.exit(f'source/cap.txt has {len(lines)} lines, vo.txt has {len(vo)}: they must match line for line')
import mlx_whisper
CAP, CAPT = [], []
for i, line in enumerate(lines):
    wav = os.path.join(V, 'vo', f'l{i + 1}.wav')
    if not os.path.isfile(wav): sys.exit(f'missing {wav}')
    parts = []
    for ph in [p.strip() for p in re.split(r'\s*\|\|?\s*', line) if p.strip()]:
        w = ph.split()
        # break at sentence ends first, then at commas, and only then into equal groups: a caption never straddles two sentences
        segs = [s for s in re.split(r'(?<=[.?!।])\s+', ph) if s.strip()]
        segs = [c for s in segs for c in ([s] if len(s.split()) <= 5 else [x for x in re.split(r'(?<=[,:;])\s+', s) if x.strip()])]
        for s in segs:
            w = s.split(); g = -(-len(w) // 5); size = -(-len(w) // g)
            parts += [' '.join(w[k:k + size]) for k in range(0, len(w), size)]
    r = mlx_whisper.transcribe(wav, path_or_hf_repo='mlx-community/whisper-large-v3-turbo', language=lang, word_timestamps=True, condition_on_previous_text=False)
    ws = [x for s in r['segments'] for x in s.get('words', [])]
    import subprocess
    dur = float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', wav], capture_output=True, text=True).stdout); n = sum(len(p.split()) for p in parts); times = []; done = 0
    for p in parts:
        a, done = done, done + len(p.split())
        if ws:   # map script word positions onto the heard words by proportion (robust when Whisper hears a different word count)
            ia, ib = min(len(ws) - 1, round(a / n * len(ws))), min(len(ws), max(1, round(done / n * len(ws)))) - 1
            st, en = (0.0 if a == 0 else float(ws[ia]['start'])), (dur if done == n else float(ws[max(ia, ib)]['end']))
        else: st, en = dur * a / n, dur * done / n
        times.append([round(max(0, st), 2), round(min(dur, max(en, st + .15)), 2)])
    for k in range(1, len(times)): times[k][0] = max(times[k][0], times[k - 1][1] - .02) if times[k][0] < times[k - 1][0] else times[k][0]
    CAP.append('|'.join(parts)); CAPT.append(times)
out = os.path.join(V, 'source', 'captions.json')
json.dump({'CAP': CAP, 'CAPT': CAPT, 'lang': lang}, open(out, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print(f'wrote {out}: {len(CAP)} lines, {sum(len(t) for t in CAPT)} caption phrases\nconst CAP = {json.dumps(CAP, ensure_ascii=False)};\nconst CAPT = {json.dumps(CAPT)};')
