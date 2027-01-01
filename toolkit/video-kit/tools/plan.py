#!/usr/bin/env python3
"""Content plan of one IP (skill content-plan): pillars, CTA, topic backlog with episode numbers, reference reels.
File: projects/<project>/<ip>/plan.json (not a brand file; it grows with the IP).

  plan.py init <project> <ip> --pillars "a;b;c" --cta none|follow|question|comment_keyword [--cta-keyword WORD --cta-asset "what we really send"]
  plan.py add  <project> <ip> --title "..." --pillar "..." --question "the viewer question it answers" [--slug s] [--source URL]
  plan.py list <project> <ip>            backlog with status (planned / made)
  plan.py has  <project> <ip> <slug>     exit 0 if the topic is planned (new.sh calls this: no video without a planned topic)
  plan.py ref  <project> <ip> <url> --hook "its first line" --format "talking head / list / screen-led ..." --why "what to learn"
  plan.py check <project> <ip>           balance across pillars, repeats, reference board size (target 15)
A topic is refused when its slug exists, or its title or question repeats an earlier one (word overlap >= 60 %)."""
import sys, os, re, json, datetime
T = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.abspath(os.path.join(T, '..', '..', '..'))
def die(m): print('error: ' + m); sys.exit(1)
if len(sys.argv) < 4: print(__doc__); sys.exit(1)
cmd, project, ip = sys.argv[1:4]; rest = sys.argv[4:]
IP = os.path.join(ROOT, 'projects', project, ip); F = os.path.join(IP, 'plan.json')
if not os.path.isfile(os.path.join(IP, 'ip.json')): die(f'no IP {project}/{ip}')
o, pos, i = {}, [], 0
while i < len(rest):
    if rest[i].startswith('--'): o[rest[i][2:]] = rest[i + 1]; i += 2
    else: pos.append(rest[i]); i += 1
load = lambda: json.load(open(F, encoding='utf-8')) if os.path.isfile(F) else None
save = lambda p: open(F, 'w', encoding='utf-8').write(json.dumps(p, indent=2, ensure_ascii=False) + '\n')
STOP = set('the a an of in on to for and or is are ka ki ke ko se mein hai kya kaise kab ye yeh wo woh की का के को से में है क्या कैसे'.split())
toks = lambda s: {w for w in re.findall(r'\w+', s.lower()) if w not in STOP and len(w) > 1}
def sim(a, b): A, B = toks(a), toks(b); return len(A & B) / max(1, min(len(A), len(B)))
CTAS = ('none', 'follow', 'question', 'comment_keyword')

if cmd == 'init':
    if load(): die('plan.json already exists')
    pil = [p.strip() for p in o.get('pillars', '').split(';') if p.strip()]
    if len(pil) < 2: die('--pillars needs 2-5 content pillars, separated by ";"')
    c = o.get('cta', '')
    if c not in CTAS: die('--cta ' + '|'.join(CTAS))
    if c == 'comment_keyword' and not (o.get('cta-keyword') and o.get('cta-asset')): die('comment_keyword needs --cta-keyword and --cta-asset (the thing we really send)')
    save({'_about': 'Content plan of this IP (skill content-plan). Topics are added with plan.py add.', 'pillars': pil,
          'cta': {'type': c, 'keyword': o.get('cta-keyword', ''), 'asset': o.get('cta-asset', 'none')}, 'min_refs': 15, 'topics': [], 'refs': []})
    print('created ' + os.path.relpath(F, ROOT)); sys.exit(0)
if cmd == 'has' and pos and pos[0].startswith('_'): sys.exit(0)     # proofs and tool self-tests are not episodes
p = load()
if p is None:
    if cmd == 'has': print(f'no content plan for {project}/{ip}: plan.py init {project} {ip} --pillars "..." --cta ...'); sys.exit(1)
    die('no plan.json: plan.py init first')
made = lambda t: os.path.isfile(os.path.join(IP, t['slug'], 'film.html'))
if cmd == 'add':
    for k in ('title', 'pillar', 'question'):
        if k not in o: die(f'--{k} is required')
    if o['pillar'] not in p['pillars']: die('pillar must be one of: ' + '; '.join(p['pillars']))
    slug = o.get('slug') or re.sub(r'[^a-z0-9]+', '-', o['title'].lower()).strip('-')[:40]
    if not re.match(r'^[a-z0-9][a-z0-9-]*$', slug): die('give --slug (lowercase letters, digits, hyphens)')
    for t in p['topics']:
        if t['slug'] == slug: die(f'slug already planned as episode {t["n"]}')
        if sim(t['title'], o['title']) >= 0.6 or sim(t['question'], o['question']) >= 0.6: die(f'repeats episode {t["n"]} "{t["title"]}": change the angle or drop it')
    n = max([t['n'] for t in p['topics']], default=0) + 1
    p['topics'].append({'n': n, 'slug': slug, 'title': o['title'], 'pillar': o['pillar'], 'question': o['question'], 'source': o.get('source', ''), 'added': str(datetime.date.today())})
    save(p); print(f'episode {n} planned: {slug}')
elif cmd == 'has':
    slug = pos[0].split('.')[0]
    if slug.startswith('_') or any(t['slug'] == slug for t in p['topics']): sys.exit(0)
    print(f'"{slug}" is not in the content plan of {project}/{ip}. Plan it first: plan.py add {project} {ip} --title ... --pillar ... --question ... --slug {slug}'); sys.exit(1)
elif cmd == 'list':
    for t in p['topics']: print(f"{t['n']:>3} {'made   ' if made(t) else 'planned'} {t['slug']:32} [{t['pillar']}] {t['title']}  ?: {t['question']}")
    print(f"CTA: {p['cta']['type']} {p['cta']['keyword']} -> {p['cta']['asset']} · {len(p['refs'])} reference reels")
elif cmd == 'ref':
    for k in ('hook', 'format', 'why'):
        if k not in o: die(f'--{k} is required (audio first: write down the first spoken line)')
    if any(r['url'] == pos[0] for r in p['refs']): die('already on the board')
    p['refs'].append({'url': pos[0], 'hook': o['hook'], 'format': o['format'], 'why': o['why'], 'added': str(datetime.date.today())}); save(p)
    print(f"{len(p['refs'])} of {p.get('min_refs', 15)} reference reels")
elif cmd == 'check':
    from collections import Counter
    c = Counter(t['pillar'] for t in p['topics']); w = []
    for pl in p['pillars']:
        if c[pl] == 0: w.append(f'pillar "{pl}" has no topic')
    if p['topics'] and max(c.values()) > 0.6 * len(p['topics']) and len(p['topics']) >= 5: w.append('one pillar holds more than 60 % of the topics')
    if len([t for t in p['topics'] if not made(t)]) < 3: w.append('fewer than 3 planned topics left in the backlog')
    if len(p['refs']) < p.get('min_refs', 15): w.append(f"reference board has {len(p['refs'])} of {p.get('min_refs', 15)} reels")
    print(f"{len(p['topics'])} topics ({sum(made(t) for t in p['topics'])} made), {len(p['refs'])} refs" + ''.join('\n  note: ' + x for x in w))
else: print(__doc__)
