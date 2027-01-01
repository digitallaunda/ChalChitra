#!/usr/bin/env python3
"""Where is each video in the process, and what is the next step.   status.py [<video_dir>]   (no argument = every video in every IP)
Nothing is stored: the stage is read from the files each gate writes, so it cannot go out of date or be set by hand.
Stages: created -> researched -> hook chosen -> script approved -> voiced -> built -> QA passed -> reviewed -> approved -> delivered"""
import sys, os, re, json, glob, hashlib, subprocess
T = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.abspath(os.path.join(T, '..', '..', '..'))
rd = lambda p: open(p, encoding='utf-8', errors='ignore').read() if os.path.isfile(p) else ''
sha = lambda p, b=False: hashlib.sha256(open(p, 'rb').read() if b else rd(p).encode()).hexdigest() if os.path.isfile(p) else ''

def stage(V):
    S = os.path.join(V, 'source'); j = lambda *a: os.path.join(V, *a)
    facts = os.path.join(S, 'facts.md')
    if not (rd(os.path.join(S, 'facts.ok')).split(' ')[0] == sha(facts) and sha(facts)):
        return 0, 'research: `researcher` agent, then facts.py check' + (' (facts sheet changed since the check)' if os.path.isfile(os.path.join(S, 'facts.ok')) else '')
    note = '' if re.search(r'\|\s*viewer_q\s*\|', rd(facts)) else ' [facts sheet has no viewer_q rows: researcher must add viewer questions first]'
    hooks = rd(os.path.join(S, 'hooks.md'))
    if not re.search(r'^DESIGNED-BY: hook-designer', hooks, re.M): return 1, 'hook gate: hook-designer, then hook-judge' + note
    if not re.search(r'^CHOSEN:', hooks, re.M):
        return 1, ('hook gate: WAITING FOR THE USER to pick a hook' if os.path.isfile(os.path.join(S, 'hooks_judge.md')) else 'hook gate: run hook-judge, measure, show the user 5') + note
    if subprocess.run([sys.executable, os.path.join(T, 'script.py'), 'status', V], capture_output=True).returncode != 0:
        s = rd(os.path.join(S, 'script.md'))
        return 2, 'script gate: ' + ('write source/script.md' if not s else 'WAITING FOR THE USER to approve the script' if os.path.isfile(os.path.join(S, 'script.ok')) and 'APPROVED:' not in s else 'script.py check')
    if not glob.glob(j('vo', '*.wav')): return 3, 'voice: script.py vo, then vo.py ip source/vo.txt vo/'
    film = j('out', 'film.mp4')
    if not os.path.isfile(film): return 4, 'film: film.html, stills, build.sh (one render at a time)'
    fs = sha(film, True)
    try: q = json.load(open(j('qa', 'result.json')))
    except Exception: q = {}
    if not (q.get('pass') and q.get('film_sha256') == fs): return 5, 'quality gate: qa.py' + (f" ({q.get('blockers')} blockers)" if q.get('film_sha256') == fs else '')
    rv = rd(j('qa', 'review.md'))
    if not (rv.startswith('REVIEW: PASS') and fs[:12] in rv): return 6, 'quality gate: qa-reviewer agent' + (' (last review: FAIL)' if rv.startswith('REVIEW: FAIL') and fs[:12] in rv else '')
    if fs[:12] not in rd(j('qa', 'APPROVED')): return 7, 'quality gate: WAITING FOR THE USER to approve the film'
    rel = os.path.relpath(V, os.path.join(ROOT, 'projects'))
    if not glob.glob(os.path.join(ROOT, 'deliver', os.path.dirname(rel), os.path.basename(rel) + '_v*.mp4')): return 8, 'deliver.sh'
    return 9, 'done (publishing is not built yet)'

NAMES = ['created', 'researched', 'hook chosen', 'script approved', 'voiced', 'built', 'QA passed', 'reviewed', 'approved', 'delivered']
if len(sys.argv) > 1: vids = [os.path.abspath(sys.argv[1])]
else:
    vids = sorted(os.path.dirname(os.path.dirname(p)) for p in glob.glob(os.path.join(ROOT, 'projects', '*', '*', '[!_]*', 'source', '')) if os.path.isfile(os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(p))), 'ip.json')))
if not vids: sys.exit('no videos inside an IP yet')
wait = 0
for V in vids:
    n, nxt = stage(V); wait += 'WAITING FOR THE USER' in nxt
    print(f"{os.path.relpath(V, os.path.join(ROOT, 'projects')):44} {n}/9 {NAMES[n]:16} next: {nxt}")
if len(vids) > 1: print(f"\n{len(vids)} videos · {wait} waiting for the user")
