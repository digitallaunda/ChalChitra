#!/usr/bin/env python3
"""Health check of the whole ChalChitra setup.   doctor.py     (exit 1 if anything required is broken)
Checks: system tools · the three Python environments · npm packages · model policy (which model each agent must use) ·
guards wired in .claude/settings.json · skills and agents present · every project/IP folder complete · learning log links."""
import os, re, sys, json, shutil, subprocess, glob
T = os.path.dirname(os.path.abspath(__file__)); KIT = os.path.dirname(T); ROOT = os.path.dirname(os.path.dirname(KIT))
bad, warn, ok = [], [], 0
def chk(cond, msg, required=True):
    global ok
    if cond: ok += 1
    else: (bad if required else warn).append(msg)
rd = lambda p: open(p, encoding='utf-8', errors='ignore').read() if os.path.isfile(p) else ''
H = os.path.expanduser
# system
for t in ('ffmpeg', 'ffprobe', 'node', 'git', 'jq', 'curl', 'swift'): chk(shutil.which(t), f'missing tool: {t}', t != 'swift')
chk(os.path.isfile('/Applications/Google Chrome.app/Contents/MacOS/Google Chrome'), 'Google Chrome is not installed (renderer)')
chk(os.path.isdir(os.path.join(KIT, 'node_modules', 'puppeteer-core')) and os.path.isdir(os.path.join(KIT, 'node_modules', 'gsap')), 'npm packages missing: run setup.sh')
def has(py, mod): return os.path.isfile(py) and subprocess.run([py, '-c', f'import {mod}'], capture_output=True).returncode == 0
chk(has(os.path.join(ROOT, '.venv/bin/python'), 'edge_tts'), '.venv without edge-tts (Hindi voice): run setup.sh')
chk(has(H('~/.venvs/whisper/bin/python'), 'mlx_whisper'), '~/.venvs/whisper without mlx-whisper (voice check, captions, words.sh): setup.sh --voice')
chk(has(H('~/.venvs/tts/bin/python'), 'soundfile'), '~/.venvs/tts missing (vo.py, English voice, recordings): setup.sh --voice')
chk(has(H('~/.venvs/tts/bin/python'), 'chatterbox'), '~/.venvs/tts has no chatterbox (English voice): setup.sh --voice', False)
# model policy
POLICY = {'hook-designer': 'fable', 'hook-judge': 'opus', 'qa-reviewer': 'opus', 'researcher': 'opus'}
for a, m in POLICY.items():
    t = rd(os.path.join(ROOT, '.claude/agents', a + '.md')); got = (re.search(r'^model:\s*(\S+)', t, re.M) or [0, 'MISSING'])[1]
    chk(got == m, f'model policy: agent {a} must use {m}, has {got}')
# guards
st = rd(os.path.join(ROOT, '.claude/settings.json'))
for h in ('guard-bash.sh', 'hook-gate-guard.sh', 'brand-guard.sh', 'hook-gate-trigger.sh'):
    chk(h in st and os.access(os.path.join(ROOT, '.claude/hooks', h), os.X_OK), f'guard not wired or not executable: {h}')
chk('mcp__claude-in-chrome' in st, 'settings.json no longer denies the Chrome tools')
for s in ('ip-brand', 'content-plan', 'research-intake', 'hook-gate', 'hook-craft', 'script-gate', 'production', 'qa-gate', 'publish', 'make-reel'):
    chk(os.path.isfile(os.path.join(ROOT, '.claude/skills', s, 'SKILL.md')), f'skill missing: {s}')
for t in ('new.sh', 'build.sh', 'deliver.sh', 'qa.py', 'qa_layout.mjs', 'facts.py', 'fetch.py', 'script.py', 'brand.py', 'plan.py', 'assets.py', 'captions.py', 'status.py', 'review.py', 'vo.py', 'say.sh', 'publish.py', 'buildq.py', 'film_meta.mjs', 'clean.py', 'reformat.sh', 'langfork.sh', 'hook_measure.py', 'brand_intake.py', 'treat.py', 'cutout.swift'):
    chk(os.path.isfile(os.path.join(T, t)), f'tool missing: tools/{t}')
# projects
for b in glob.glob(os.path.join(ROOT, 'projects', '*', 'brand.json')):
    P = os.path.dirname(b); bj = json.load(open(b)); n = os.path.basename(P)
    chk(os.path.isfile(os.path.join(P, bj.get('logo', 'x'))), f'{n}: logo file missing')
    chk(os.path.isfile(os.path.join(P, 'compliance.json')), f'{n}: no compliance.json')
    for i in glob.glob(os.path.join(P, '*', 'ip.json')):
        I = os.path.dirname(i); nm = n + '/' + os.path.basename(I)
        for f in ('style.css', 'ip.js', 'starter.html', 'STYLE.md', 'data.json'): chk(os.path.isfile(os.path.join(I, f)), f'{nm}: missing {f}')
        chk(os.path.isfile(os.path.join(I, 'plan.json')), f'{nm}: no content plan yet: the user must give its pillars and CTA (plan.py init); no video can start in it before that', False)
        dj = os.path.join(I, 'data.json'); chk(os.path.isfile(dj) and json.load(open(dj)).get('confirmed'), f'{nm}: data.json not confirmed by the user', False)
        chk(os.path.isfile(os.path.join(I, 'proof.png')), f'{nm}: no proof.png (brand.py proof)', False)
# learning log: every lesson must point at a file that exists
for l in rd(os.path.join(ROOT, 'docs', 'LEARNING.md')).splitlines():
    m = re.match(r'\|\s*\d{4}-\d\d-\d\d\s*\|.*\|\s*`([^`]+)`', l)
    if m: chk(os.path.exists(os.path.join(ROOT, m.group(1))), f'learning log points to a missing file: {m.group(1)}')
chk(os.path.isdir(os.path.join(ROOT, '.git')), 'ChalChitra is not a git repository (no version history)')
print(f'{ok} checks ok, {len(warn)} warnings, {len(bad)} problems')
for w in warn: print('  warn    ' + w)
for b in bad: print('  PROBLEM ' + b)
sys.exit(1 if bad else 0)
