#!/usr/bin/env python3
"""Voice hook candidates and measure them (hook-gate step 4).
  hook_measure.py <hooks_test.txt> <outdir> [--voice hi-IN-MadhurNeural] [--rate +25%] [--lang hi]
hooks_test.txt: one hook per line; mark the payoff word with *asterisks*; " | " = short pause. Lines starting with # are skipped.
Prints: total length, payoff time (estimated from Whisper word timings by word position), PASS/FAIL by the hook-gate limits:
  one-part hook (one sentence): total <= 3.5 s and the payoff word by 2.0 s
  two-part hook (a question or statement, then the turn): total <= 5.0 s and the first part finished by 3.0 s
--limit overrides the total for both kinds."""
import sys, os, re, subprocess, argparse
HERE = os.path.dirname(os.path.abspath(__file__))
ap = argparse.ArgumentParser(); ap.add_argument('file'); ap.add_argument('outdir')
ap.add_argument('--voice', default='hi-IN-MadhurNeural'); ap.add_argument('--rate', default='+25%')
ap.add_argument('--lang', default='hi'); ap.add_argument('--limit', type=float, default=None)
a = ap.parse_args(); os.makedirs(a.outdir, exist_ok=True)
lines = [l.strip() for l in open(a.file, encoding='utf-8') if l.strip() and not l.startswith('#')]
for i, line in enumerate(lines, 1):
    words = [w for w in line.replace('|', ' ').split()]
    k = next((j for j, w in enumerate(words) if w.startswith('*')), None)
    clean = line.replace('*', '')
    wav = os.path.join(a.outdir, f'hook{i}.wav')
    subprocess.run([os.path.join(HERE, 'say.sh'), wav, a.voice, clean, a.rate], check=True, capture_output=True, env={**os.environ, 'FX': '0'})
    dur = float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', wav], capture_output=True, text=True).stdout)
    out = subprocess.run([os.path.join(HERE, 'words.sh'), wav], capture_output=True, text=True, env={**os.environ, 'WLANG': a.lang}).stdout
    times = [float(m) for m in re.findall(r'@(-?\d+\.\d+)', out)]
    pay = None
    if k is not None and times:
        idx = min(len(times) - 1, round(k * (len(times) - 1) / max(1, len(words) - 1)))
        pay = times[idx]
    parts = [p for p in re.split(r'(?<=[.?!।])\s+', clean.strip()) if p.strip()]; two = len(parts) >= 2
    if two:
        n1 = len(parts[0].split()); first_end = times[min(len(times) - 1, round(n1 * (len(times) - 1) / max(1, len(words) - 1)))] if times else None
        lim = a.limit or 5.0; ok = dur <= lim and (first_end is None or first_end <= 3.0)
        print(f'hook{i}: {dur:4.2f}s (limit {lim})  two-part, first part ends {"?" if first_end is None else f"{first_end:4.2f}s"}  {"PASS" if ok else "FAIL"}  | {clean}')
    else:
        lim = a.limit or 3.5; ok = dur <= lim and (pay is None or pay <= 2.0)
        print(f'hook{i}: {dur:4.2f}s (limit {lim})  one-part, payoff {"?" if pay is None else f"{pay:4.2f}s"}  {"PASS" if ok else "FAIL"}  | {clean}')
