#!/usr/bin/env python3
"""Script gate for one video (skill script-gate).
  script.py init <video_dir>      write source/script.md skeleton with the CHOSEN hook as beat 1
  script.py check <video_dir>     verify it; on success writes source/script.ok
  script.py approve <video_dir>   record the user's approval (run ONLY after the user says OK)
  script.py vo <video_dir>        write source/vo.txt from the VO column (needs check + approval)

source/script.md:
  header lines:   language: hi|en     target_seconds: 45     answers_hook_at: 7     cta_asset: <what we really send, or none>
                  trigger: <everyday cue that should bring the video to mind>     retell: <one-sentence retelling that contains the lesson>   (KB 19)
  beat table:     | # | role | VO | on screen | visual | facts |
  roles: hook, setup, point, proof, rehook, payoff, cta        facts: F ids from source/facts.md, or -
Checks: beat 1 is the chosen hook, word for word · 5-10 beats · one rehook at 30-65 % · a payoff in the last 40 % that the header points to ·
a cta as the last beat · length 30-58 s at 145 WPM · hook <= 12 words, other beats <= 28 · on-screen text 1-6 words · a visual for every beat ·
cited facts exist · every number in digits is in the facts sheet · a beat with digits cites a fact · banned phrases · CTA promises only what cta_asset says."""
import sys, os, re, hashlib, datetime
cmd, V = sys.argv[1], os.path.abspath(sys.argv[2]); SRC = os.path.join(V, 'source'); F = os.path.join(SRC, 'script.md')
read = lambda p: open(p, encoding='utf-8').read() if os.path.isfile(p) else ''
norm = lambda s: re.sub(r'[\s|*"“”\'’.,?!।-]+', ' ', s.lower()).strip()
ROLES = ['hook', 'setup', 'point', 'proof', 'rehook', 'payoff', 'cta']
BANNED = ['aaj hum', 'आज हम', 'is video mein', 'इस वीडियो में', 'hello doston', 'दोस्तों', 'kya aap jaante', 'क्या आप जानते', 'world-class', 'world class',
          'best-in-class', 'ultra-luxury', 'ultra luxury', 'game changer', 'game-changer', 'in this video', "let's dive", 'without further ado']
def chosen():
    m = re.search(r'^CHOSEN:.*?["“](.+?)["”]', read(os.path.join(SRC, 'hooks.md')), re.M)
    return m.group(1).strip() if m else ''
def body(t): return '\n'.join(l for l in t.splitlines() if not l.startswith('APPROVED:')).rstrip()
def sha(t): return hashlib.sha256(body(t).encode()).hexdigest()
def nums(s):
    out = set()
    for m in re.findall(r'\d[\d,]*(?:\.\d+)?', s):
        v = m.replace(',', '').rstrip('.'); out.add(v.rstrip('0').rstrip('.') if '.' in v else v)
    return out

if cmd == 'init':
    if os.path.exists(F): sys.exit('source/script.md already exists')
    h = chosen()
    if not h: sys.exit('no CHOSEN hook in source/hooks.md (hook-gate first)')
    open(F, 'w', encoding='utf-8').write(f"""# Script: {os.path.basename(V)}
language: hi
target_seconds: 45
answers_hook_at: 6
cta_asset: none
topic_type: TODO one of sales | legal | finance | market | other (decides the disclaimer)
trigger: TODO the everyday moment in the viewer's week that should remind him of this video
retell: TODO the one sentence he would say to a colleague afterwards (it must contain the lesson)

| # | role | VO | on screen | visual | facts |
|---|---|---|---|---|---|
| 1 | hook | {h} | TODO | TODO (moving at frame 0) | - |
| 2 | setup | TODO | TODO | TODO | - |
| 3 | point | TODO | TODO | TODO | F1 |
| 4 | rehook | TODO | TODO | TODO | - |
| 5 | proof | TODO | TODO | TODO | F2 |
| 6 | payoff | TODO | TODO | TODO | - |
| 7 | cta | TODO | TODO | TODO | - |
""")
    print('wrote ' + F); sys.exit(0)

t = read(F)
if not t: sys.exit('SCRIPT CHECK FAILED: no source/script.md (script.py init)')
hdr = dict(re.findall(r'^(language|target_seconds|answers_hook_at|cta_asset|trigger|retell|topic_type):\s*(.+)$', t, re.M))
rows = [[c.strip() for c in l.strip().strip('|').split('|')] for l in t.splitlines() if re.match(r'\|\s*\d+\s*\|', l)]
# VO text may contain " | " pause marks: re-join the middle columns when a row has more than 6 cells
beats = []
for r in rows:
    if len(r) < 6: beats.append(None); continue
    beats.append({'n': r[0], 'role': r[1].lower(), 'vo': ' | '.join(r[2:len(r) - 3]), 'screen': r[-3], 'visual': r[-2], 'facts': r[-1]})

if cmd == 'status':      # used by the guard hook: exit 0 only if checked, unchanged and approved by the user
    sys.exit(0 if read(os.path.join(SRC, 'script.ok')).split(' ')[0] == sha(t) and 'APPROVED:' in t else 1)
if cmd in ('approve', 'vo'):
    ok = read(os.path.join(SRC, 'script.ok')).split(' ')[0]
    if ok != sha(t): sys.exit('run script.py check first (script changed or never checked)')
    if cmd == 'approve':
        if 'APPROVED:' not in t: open(F, 'a', encoding='utf-8').write(f'\nAPPROVED: user, {datetime.date.today()}\n')
        print('approval recorded'); sys.exit(0)
    if 'APPROVED:' not in t: sys.exit('the user has not approved the script (script.py approve, only after the user says OK)')
    open(os.path.join(SRC, 'vo.txt'), 'w', encoding='utf-8').write(f"# VO for {os.path.basename(V)}, generated from script.md by script.py (do not edit by hand)\n" + ''.join(b['vo'] + '\n' for b in beats))
    print(f'wrote source/vo.txt ({len(beats)} lines)'); sys.exit(0)

bad, warn = [], []
if any(b is None for b in beats): bad.append('every beat row needs 6 columns: # | role | VO | on screen | visual | facts'); beats = [b for b in beats if b]
if 'TODO' in body(t): bad.append('still has TODO')
try: TGT = float(hdr.get('target_seconds', 45))
except ValueError: TGT = 45
# length classes: 15 s (12-22 s, 3-6 beats, re-hook optional) · 30 s (24-36 s, 4-8 beats) · 45-60 s (30-58 s, 5-10 beats)
LO, HI, MINB, MAXB, SHORT = (12, 22, 3, 6, True) if TGT <= 20 else (24, 36, 4, 8, False) if TGT <= 34 else (30, 58, 5, 10, False)
if not MINB <= len(beats) <= MAXB: bad.append(f'{len(beats)} beats (need {MINB}-{MAXB} for a {TGT:.0f} s video)')
import json as _json
_ipd = os.path.dirname(V); _prd = os.path.dirname(_ipd)
_rj = lambda p: _json.load(open(p, encoding='utf-8')) if os.path.isfile(p) else {}
COMP, PLAN = _rj(os.path.join(_prd, 'compliance.json')), _rj(os.path.join(_ipd, 'plan.json'))
TT = hdr.get('topic_type', '').strip().lower()
if COMP and TT not in ('sales', 'legal', 'finance', 'market', 'other'): bad.append('header topic_type: must be sales, legal, finance, market or other (the project has compliance rules)')
_suf = os.path.basename(V).split('.')[1] if '.' in os.path.basename(V) else ''
if _suf and hdr.get('language', '').strip() != _suf: bad.append(f'this is the "{_suf}" language version: header language must be {_suf}')
QUOTED = set(re.findall(r'^\|\s*(F\d+)\s*\|\s*quoted\s*\|', read(os.path.join(SRC, 'facts.md')), re.M))
ATTRIB = re.compile(r'के अनुसार|के मुताबिक|कहता है|कहते हैं|का दावा|ke anusaar|according to|says|claims|as quoted', re.I)
for k in ('language', 'target_seconds', 'answers_hook_at', 'cta_asset', 'trigger', 'retell'):
    if k not in hdr: bad.append(f'header line missing: {k}:')
facts_text = read(os.path.join(SRC, 'facts.md')); fids = set(re.findall(r'^\|\s*(F\d+)\s*\|', facts_text, re.M)); fnums = nums(facts_text)
W = lambda s: len(s.replace('|', ' ').split())
if beats:
    h = chosen()
    if beats[0]['role'] != 'hook': bad.append('beat 1 must have role hook')
    elif not h: bad.append('no CHOSEN hook in source/hooks.md')
    elif norm(beats[0]['vo']) != norm(h): bad.append(f'beat 1 VO is not the chosen hook, word for word. Chosen: "{h}"')
    if beats[-1]['role'] != 'cta': bad.append('the last beat must be the cta')
    total = sum(W(b['vo']) for b in beats); secs = total / 145 * 60
    if not LO <= secs <= HI: bad.append(f'{total} words ≈ {secs:.0f} s at 145 WPM (need {LO}-{HI} s for target_seconds {TGT:.0f})')
    try:
        tgt = float(hdr.get('target_seconds', 0))
        if tgt and abs(secs - tgt) > 8: warn.append(f'estimated {secs:.0f} s vs target_seconds {tgt:.0f}')
    except ValueError: bad.append('target_seconds must be a number')
    cum = 0; reh = []
    for i, b in enumerate(beats):
        pos = cum / max(1, total); cum += W(b['vo'])
        if b['role'] not in ROLES: bad.append(f"beat {b['n']}: unknown role {b['role']} (use {', '.join(ROLES)})")
        lim = 12 if b['role'] == 'hook' else 28
        if W(b['vo']) > lim: bad.append(f"beat {b['n']} ({b['role']}): {W(b['vo'])} words (max {lim})")
        if W(b['vo']) < 2: bad.append(f"beat {b['n']}: VO too short")
        sw = len([w for w in b['screen'].split() if re.search(r'\w', w)])   # symbols like → · are not words
        if not 1 <= sw <= 6 or b['screen'] == '-': bad.append(f"beat {b['n']}: on-screen text must be 1-6 words (has {sw})")
        if len(b['visual']) < 8: bad.append(f"beat {b['n']}: visual idea missing")
        if b['role'] == 'rehook': reh.append(pos)
        cited = re.findall(r'F\d+', b['facts'])
        for c in cited:
            if c not in fids: bad.append(f"beat {b['n']}: cites {c}, which is not in source/facts.md")
        dn = nums(b['vo'] + ' ' + b['screen'])
        miss = sorted(x for x in dn if x not in fnums and float(x) >= 10)
        if miss: bad.append(f"beat {b['n']}: numbers not in the facts sheet: {', '.join(miss)}")
        if dn and any(float(x) >= 10 for x in dn) and not cited: bad.append(f"beat {b['n']}: shows a number but cites no fact")
        if b['role'] in ('point', 'proof') and not cited: warn.append(f"beat {b['n']} ({b['role']}) cites no fact")
        low = (b['vo'] + ' ' + b['screen']).lower()
        for p in BANNED:
            if p in low: bad.append(f"beat {b['n']}: banned phrase \"{p}\"")
        for p in COMP.get('banned', []):
            if p.lower() in low: bad.append(f"beat {b['n']}: compliance: \"{p}\" is a banned claim word for this project")
        if any(c in QUOTED for c in cited) and not ATTRIB.search(b['vo']): bad.append(f"beat {b['n']}: uses a 'quoted' fact (a claim we could not verify) without saying whose claim it is (के अनुसार / according to ...)")
        for s in re.split(r'[.?!।]', b['vo']):
            if W(s) > 16: warn.append(f"beat {b['n']}: a sentence of {W(s)} words (keep spoken sentences under ~14)")
    if SHORT and not reh: pass
    elif len(reh) != 1: bad.append(f'{len(reh)} rehook beats (need exactly 1)')
    elif not 0.30 <= reh[0] <= 0.65: bad.append(f'the rehook starts at {reh[0]*100:.0f}% of the words (need 30-65%)')
    pay = [i for i, b in enumerate(beats) if b['role'] == 'payoff']
    if not pay: bad.append('no payoff beat')
    else:
        try:
            a = int(hdr.get('answers_hook_at', 0)); idx = next((i for i, b in enumerate(beats) if b['n'] == str(a)), None)
            if idx is None or beats[idx]['role'] != 'payoff': bad.append('answers_hook_at must point to a payoff beat')
            elif idx < len(beats) * 0.55: bad.append(f'the hook is answered at beat {a}: too early, the viewer has no reason to stay (payoff in the last 40%)')
        except ValueError: bad.append('answers_hook_at must be a beat number')
    if not any(re.findall(r'F\d+', b['facts']) for b in beats): bad.append('the script cites no fact at all')
    cta = beats[-1]['vo'].lower(); asset = hdr.get('cta_asset', 'none').strip().lower()
    pc = PLAN.get('cta')
    if pc:
        if pc['type'] == 'comment_keyword':
            if pc['keyword'].lower() not in cta: bad.append(f"the IP's CTA is the comment keyword \"{pc['keyword']}\": the cta beat must say it")
            if asset != pc['asset'].strip().lower(): bad.append(f"cta_asset must be the IP's asset: {pc['asset']}")
        elif asset not in ('', 'none'): bad.append(f"the IP's CTA type is {pc['type']}: cta_asset must be none (we promise nothing we do not send)")
    if re.search(r'comment|dm|link|bhej|भेज|send', cta) and asset in ('', 'none') and not (pc and pc['type'] == 'question'): bad.append('the CTA promises to send something but cta_asset is none: promise only what we really deliver')
ok = os.path.join(SRC, 'script.ok')
if bad:
    if os.path.exists(ok): os.remove(ok)
    print('SCRIPT CHECK FAILED:'); [print(' - ' + b) for b in bad]; [print(' ~ ' + w) for w in warn]; sys.exit(1)
open(ok, 'w').write(sha(t) + ' ' + str(datetime.date.today()) + '\n')
print(f"script ok: {len(beats)} beats, {total} words ≈ {secs:.0f} s" + (f' ({len(warn)} notes)' if warn else '')); [print(' ~ ' + w) for w in warn]
