#!/usr/bin/env python3
"""Disk use per video, and removal of render leftovers that can be made again.   clean.py [--do]
Without --do it only reports. With --do it removes, per video: out/.seg/ (render segments), out/*_silent.mp4, out/*.wav mixes and out/stills/.
It never touches the film, earlier versions (out/versions/), voice files, sources, QA results or anything in deliver/."""
import sys, os, glob, shutil
ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..')); DO = '--do' in sys.argv
def size(p):
    if os.path.isfile(p): return os.path.getsize(p)
    return sum(os.path.getsize(os.path.join(d, f)) for d, _, fs in os.walk(p) for f in fs if not os.path.islink(os.path.join(d, f)))
tot = free = 0
for out in sorted(set(glob.glob(os.path.join(ROOT, 'projects', '*', '*', '*', 'out')))):
    V = os.path.dirname(out); junk = [p for p in [os.path.join(out, '.seg'), os.path.join(out, 'stills')] + glob.glob(os.path.join(out, '*_silent.mp4')) + glob.glob(os.path.join(out, '*.wav')) if os.path.exists(p)]
    a, j = sum(size(os.path.join(V, x)) for x in os.listdir(V) if x != 'node_modules'), sum(size(p) for p in junk); tot += a; free += j
    print(f"{a / 1e6:7.0f} MB  ({j / 1e6:5.0f} MB can go)  {os.path.relpath(V, ROOT)}")
    if DO:
        for p in junk: shutil.rmtree(p) if os.path.isdir(p) else os.remove(p)
print(f"total {tot / 1e6:.0f} MB; {'removed' if DO else 'removable with --do'}: {free / 1e6:.0f} MB")
