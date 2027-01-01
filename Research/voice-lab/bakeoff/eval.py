"""Score bake-off outputs: ~/.venvs/whisper/bin/python -I eval.py [filter]
   Per file: duration, WPM, pitch range (semitones, 5-95%), silence share, Whisper transcript (hi for H lines, en for E lines).
   Writes out/scores.tsv. Numbers help; the final judge is listening."""
import sys, glob, os, re, numpy as np, librosa, mlx_whisper, difflib
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'out')
WORDS = {'H1': 13, 'H2': 23, 'E1': 18, 'E2': 22}
REF_E = {'E1': 'your builder says twelve hundred square feet the space you actually walk on just seven hundred and eighty',
         'E2': 'at five thousand rupees per square foot the real rate on the space you can use is seven thousand six hundred and ninety two'}
NUM = {'1200': 'twelve hundred', '780': 'seven hundred and eighty', '5000': 'five thousand', '5,000': 'five thousand', '7692': 'seven thousand six hundred and ninety two', '7,692': 'seven thousand six hundred and ninety two'}
def norm_en(s):
    s = s.lower()
    for k, v in NUM.items(): s = s.replace(k, v)
    return re.sub(r"[^a-z ]", " ", s).split()
flt = sys.argv[1] if len(sys.argv) > 1 else ''
rows = []
for f in sorted(glob.glob(f'{D}/*.wav')):
    name = os.path.basename(f)[:-4]
    if flt not in name: continue
    key = name.split('_')[-1]
    y, sr = librosa.load(f, sr=16000); dur = len(y) / sr
    f0, _, _ = librosa.pyin(y, fmin=65, fmax=420, sr=sr, frame_length=1024); f0 = f0[~np.isnan(f0)]
    rng = 12 * np.log2(np.percentile(f0, 95) / np.percentile(f0, 5)) if len(f0) > 10 else 0
    rms = librosa.feature.rms(y=y, frame_length=320, hop_length=320)[0]; db = 20 * np.log10(rms + 1e-9)
    sil = (db < db.max() - 40).mean()
    r = mlx_whisper.transcribe(f, path_or_hf_repo='mlx-community/whisper-large-v3-turbo', language='hi' if key[0] == 'H' else 'en', condition_on_previous_text=False)
    txt = r['text'].strip()
    acc = difflib.SequenceMatcher(None, REF_E[key].split(), norm_en(txt)).ratio() if key in REF_E else float('nan')
    rows.append((name, dur, WORDS[key] / dur * 60, rng, sil, acc, txt))
with open(f'{D}/scores.tsv', 'w') as o:
    o.write('file\tdur\twpm\tpitch_st\tsilence\ten_match\theard\n')
    for r in rows: o.write('\t'.join([r[0], f'{r[1]:.2f}', f'{r[2]:.0f}', f'{r[3]:.1f}', f'{r[4]:.2f}', f'{r[5]:.2f}', r[6]]) + '\n')
for n, d, w, p, s, a, t in rows:
    print(f'{n:28} {d:5.1f}s {w:4.0f}wpm {p:5.1f}st sil{s*100:3.0f}% {"" if a != a else f"en{a:.2f}"}  | {t[:95]}')
