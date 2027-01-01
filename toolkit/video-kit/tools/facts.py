#!/usr/bin/env python3
"""Facts sheet for one video (skill research-intake).
  facts.py init <video_dir>     write an empty source/facts.md with the fields this IP requires (from the IP's data.json)
  facts.py check <video_dir>    verify it; on success writes source/facts.ok (the script, VO and film are blocked without it)

source/facts.md rows:   | F1 | <field> | <the fact, as we will say it> | "<exact phrase copied from the source>" | S1 | <as of, e.g. 2026-10, or -> |
Rules checked:  every exact phrase is really in the cited source file · source exists and its tier is allowed for this IP ·
tier 4 is never a fact · a number from a tier-3 source needs a second source (S1+S2) · every required field of the IP is covered ·
fields that need a date have one · unsourced claims listed under "## Not usable" are fine (they are just not facts)."""
import sys, os, re, json, hashlib, datetime
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from brand import find_ip
DEFAULT = {'fields': [{'key': 'core_claim', 'label': 'The one main point of the episode', 'required': True},
                      {'key': 'proof', 'label': 'A number or concrete example that proves it', 'required': True}],
           'allowed_tiers': [1, 2, 3], 'min_sources_for_tier3_numbers': 2}
cmd, V = sys.argv[1], os.path.abspath(sys.argv[2]); SRC = os.path.join(V, 'source'); F = os.path.join(SRC, 'facts.md')
ipdir = find_ip(V); dj = os.path.join(ipdir, 'data.json') if ipdir else ''
D = json.load(open(dj)) if dj and os.path.isfile(dj) else DEFAULT
norm = lambda s: re.sub(r'\s+', ' ', s.lower().replace('’', "'").replace('‘', "'").replace('“', '"').replace('”', '"').replace('—', '-').replace('–', '-')).strip()

if cmd == 'init':
    if os.path.exists(F): sys.exit('source/facts.md already exists')
    os.makedirs(SRC, exist_ok=True)
    rows = ''.join(f"| F{i+1} | {f['key']} | TODO | \"TODO exact phrase\" | S1 | {'TODO date' if f.get('needs_date') else '-'} |\n" for i, f in enumerate(D['fields']))
    need = ''.join(f"- `{f['key']}`{' (required)' if f.get('required') else ''}{' (needs an as-of date)' if f.get('needs_date') else ''}: {f['label']}\n" for f in D['fields'])
    open(F, 'w', encoding='utf-8').write(f"# Facts: {os.path.basename(V)}\n\nFields this IP needs per episode:\n{need}\nOnly rows in this table may appear in the hook, script, voiceover or on screen.\n\n| id | field | fact (as we will say it) | exact phrase in the source | source | as of |\n|---|---|---|---|---|---|\n{rows}\n## Not usable\nClaims found in the sources that have no backing (list them so nobody uses them):\n- \n")
    print('wrote ' + F); sys.exit(0)

bad, warn = [], []
reg = os.path.join(SRC, 'sources.json'); S = {s['id']: s for s in (json.load(open(reg)) if os.path.isfile(reg) else [])}
if not os.path.isfile(F): sys.exit('FACTS CHECK FAILED: no source/facts.md (facts.py init)')
text = open(F, encoding='utf-8').read(); cache, seen = {}, set()
rows = [[c.strip() for c in l.strip().strip('|').split('|')] for l in text.splitlines() if re.match(r'\|\s*F\d+\s*\|', l)]
if not rows: bad.append('no fact rows')
for r in rows:
    if len(r) < 6: bad.append(f'{r[0]}: needs 6 columns'); continue
    fid, field, fact, phrase, srcs, asof = r[:6]; seen.add(field)
    if 'TODO' in fact + phrase + asof: bad.append(f'{fid}: still has TODO'); continue
    ids = [x.strip() for x in srcs.split('+') if x.strip()]; tiers = []
    for q, sid in zip([p.strip().strip('"').strip() for p in phrase.split('" + "')] if '" + "' in phrase else [phrase.strip().strip('"')] * len(ids), ids):
        s = S.get(sid)
        if not s: bad.append(f'{fid}: source {sid} is not in sources.json (fetch.py)'); continue
        tiers.append(s['tier'])
        if sid not in cache: cache[sid] = norm(open(os.path.join(V, s['file']), encoding='utf-8').read())
        if norm(q) not in cache[sid]: bad.append(f'{fid}: phrase not found in {sid}: "{q[:60]}"')
        if s['tier'] not in D.get('allowed_tiers', [1, 2, 3]): bad.append(f"{fid}: {sid} is tier {s['tier']}, not allowed for this IP")
        if s['tier'] == 4: bad.append(f'{fid}: tier 4 sources are for ideas only, never a fact')
    if tiers and min(tiers) >= 3 and re.search(r'\d', fact) and len(set(ids)) < D.get('min_sources_for_tier3_numbers', 2):
        bad.append(f'{fid}: a number from a tier-3 source needs {D.get("min_sources_for_tier3_numbers", 2)} sources (write S1+S2 and "phrase one" + "phrase two")')
    fd = next((f for f in D['fields'] if f['key'] == field), None)
    if fd is None and field not in ('extra', 'viewer_q', 'quoted'): warn.append(f'{fid}: field "{field}" is not in this IP\'s data.json (use "extra" for additional facts)')
    if fd and fd.get('needs_date') and not re.search(r'\d{4}', asof): bad.append(f'{fid}: field {field} needs an as-of date')
for f in D['fields']:
    if f.get('required') and f['key'] not in seen: bad.append(f"required field missing: {f['key']} ({f['label']})")
ok = os.path.join(SRC, 'facts.ok')
if bad:
    if os.path.exists(ok): os.remove(ok)
    print('FACTS CHECK FAILED:'); [print(' - ' + b) for b in bad]; [print(' ~ ' + w) for w in warn]; sys.exit(1)
open(ok, 'w').write(hashlib.sha256(text.encode()).hexdigest() + ' ' + str(datetime.date.today()) + '\n')
print(f'facts ok: {len(rows)} facts from {len(S)} sources' + (f' ({len(warn)} notes)' if warn else '')); [print(' ~ ' + w) for w in warn]
