#!/usr/bin/env python3
"""Publishing, the part that needs no accounts: export package, post copy, the user's OK to publish, schedule.   (skill publish)
Uploading itself is NOT built (it needs the user's Meta and Google apps); `dry-run` shows exactly what an upload would send.

  publish.py post-init <video_dir>            write source/post.json skeleton (caption, hashtags, title, description per platform)
  publish.py check <video_dir>                check the post copy: lengths, hashtags, numbers in the facts sheet, banned claim words,
                                              the IP's CTA, the disclaimer, credits owed
  publish.py prep <video_dir> [--cover 1.0]   export package in deliver/<project>/<ip>/<slug>/: film with the standard name, cover.jpg,
                                              post.json, package.json. Only for a film that passed all three layers of the quality gate.
  publish.py ok <video_dir> "<the user's words>"   record the user's OK to publish THIS package (film + post copy). Only on their word.
  publish.py schedule-init <project> --tz Asia/Kolkata
  publish.py cadence <project> <ip> --days mon,wed,fri --time 18:30 --platforms instagram,youtube
  publish.py slot <video_dir>                 give the package the next free slot of its IP on each platform (needs the user's OK)
  publish.py calendar <project>               the queue, in order
  publish.py dry-run <project>                what would be uploaded next, field by field (nothing is sent)
File name: <project>-<ip>-e<NN>-<slug>[-<lang>]-v<K>.mp4 (NN = episode number from the IP's plan).
Limits used by `check` (ours, on the safe side; re-check each platform's current API documentation when the upload tool is built):
Instagram / Facebook caption <= 2200 characters, first line <= 125, 3-8 hashtags · YouTube title <= 70 (hard 100), description <= 5000."""
import sys, os, re, json, hashlib, datetime, subprocess, shutil
T = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.abspath(os.path.join(T, '..', '..', '..'))
def die(m): print('error: ' + m); sys.exit(1)
rd = lambda p: open(p, encoding='utf-8').read() if os.path.isfile(p) else ''
def rj(p, d=None):
    try: return json.load(open(p, encoding='utf-8'))
    except Exception: return {} if d is None else d
wj = lambda p, d: open(p, 'w', encoding='utf-8').write(json.dumps(d, indent=2, ensure_ascii=False) + '\n')
if len(sys.argv) < 3: print(__doc__); sys.exit(1)
cmd = sys.argv[1]; rest = sys.argv[3:]; o, pos, i = {}, [], 0
while i < len(rest):
    if rest[i].startswith('--'): o[rest[i][2:]] = rest[i + 1]; i += 2
    else: pos.append(rest[i]); i += 1
DAYS = ['mon', 'tue', 'wed', 'thu', 'fri', 'sat', 'sun']
def nums(s):
    out = set()
    for m in re.findall(r'\d[\d,]*(?:\.\d+)?', s):
        v = m.replace(',', '').rstrip('.')
        try:
            if float(v) >= 10: out.add(v.rstrip('0').rstrip('.') if '.' in v else v)
        except ValueError: pass
    return out
def ctx(V):
    V = os.path.abspath(V); IP = os.path.dirname(V); PR = os.path.dirname(IP)
    if not os.path.isfile(os.path.join(IP, 'ip.json')): die('not a video inside an IP')
    return V, IP, PR, os.path.basename(V), os.path.basename(IP), os.path.basename(PR)
def film_sha(V):
    f = os.path.join(V, 'out', 'film.mp4')
    return hashlib.sha256(open(f, 'rb').read()).hexdigest() if os.path.isfile(f) else ''
def post_check(V, IP, PR):
    p = rj(os.path.join(V, 'source', 'post.json')); bad = []
    if not p: return ['no source/post.json (publish.py post-init)'], p
    if 'TODO' in json.dumps(p, ensure_ascii=False): bad.append('post.json still has TODO')
    plat = p.get('platforms', {})
    if not plat: bad.append('no platforms')
    facts = rd(os.path.join(V, 'source', 'facts.md')); comp = rj(os.path.join(PR, 'compliance.json')); plan = rj(os.path.join(IP, 'plan.json'))
    script = rd(os.path.join(V, 'source', 'script.md')); tt = (re.search(r'^topic_type:\s*(\S+)', script, re.M) or [0, ''])[1].lower()
    dis = comp.get('disclaimers', {}).get(tt); cta = plan.get('cta', {})
    assets = rj(os.path.join(V, 'assets', 'ASSETS.json'), []); owed = [a['author'] for a in assets if a.get('licence') == 'cc-by']
    for name, d in plat.items():
        text = ' '.join(str(d.get(k, '')) for k in ('caption', 'title', 'description')); tags = d.get('hashtags', d.get('tags', []))
        if name in ('instagram', 'facebook'):
            c = d.get('caption', '')
            if not c: bad.append(f'{name}: no caption')
            if len(c) > 2200: bad.append(f'{name}: caption is {len(c)} characters (max 2200)')
            if len(c.split('\n')[0]) > 125: bad.append(f'{name}: the first line is {len(c.split(chr(10))[0])} characters (max 125: it is all a viewer sees before "more")')
            if not 3 <= len(tags) <= 8: bad.append(f'{name}: {len(tags)} hashtags (use 3-8)')
        if name == 'youtube':
            if not d.get('title'): bad.append('youtube: no title')
            if len(d.get('title', '')) > 70: bad.append(f"youtube: title is {len(d['title'])} characters (keep to 70)")
            if len(d.get('description', '')) > 5000: bad.append('youtube: description over 5000 characters')
        for t in tags:
            if not re.fullmatch(r'#?[^\s#]+', t): bad.append(f'{name}: bad hashtag "{t}"')
        miss = sorted(nums(text) - nums(facts), key=float)
        if miss: bad.append(f'{name}: numbers not in the facts sheet: {", ".join(miss)}')
        for b in comp.get('banned', []):
            if b.lower() in text.lower(): bad.append(f'{name}: banned claim word "{b}"')
        if dis and dis not in text: bad.append(f'{name}: topic type "{tt}" needs the disclaimer in the text: "{dis}"')
        low = text.lower()
        if cta.get('type') == 'comment_keyword':
            if cta['keyword'].lower() not in low: bad.append(f"{name}: the IP's CTA keyword \"{cta['keyword']}\" is missing")
        elif re.search(r'comment\s+["“]?\w+["”]?\s+(to|for|and)|dm me|link in bio|भेज दूँगा|bhej dunga', low): bad.append(f"{name}: promises to send something, but the IP's CTA is \"{cta.get('type', 'none')}\"")
        for a in owed:
            if a not in text: bad.append(f'{name}: credit owed to {a} (a cc-by asset) is missing')
    return bad, p
def gate(V):
    sha = film_sha(V)
    if not sha: die('no out/film.mp4')
    q = rj(os.path.join(V, 'qa', 'result.json')); rv = rd(os.path.join(V, 'qa', 'review.md'))
    if not (q.get('pass') and q.get('film_sha256') == sha): die('automatic QA has not passed for this film file')
    if not (rv.startswith('REVIEW: PASS') and sha[:12] in rv): die('the independent review has not passed for this film file')
    if sha[:12] not in rd(os.path.join(V, 'qa', 'APPROVED')): die('the user has not approved this film')
    if subprocess.run([sys.executable, os.path.join(T, 'review.py'), 'decisions', V], capture_output=True).returncode: die('not every QA warning has a written decision in NOTES.md')
    return sha
def pkg_dir(V, vid, ip, pr): return os.path.join(ROOT, 'deliver', pr, ip, vid)
def pkg_sha(P): return hashlib.sha256((rj(os.path.join(P, 'package.json')).get('film_sha256', '') + rd(os.path.join(P, 'post.json'))).encode()).hexdigest()[:12]

if cmd == 'post-init':
    V, IP, PR, vid, ip, pr = ctx(sys.argv[2]); f = os.path.join(V, 'source', 'post.json')
    if os.path.isfile(f): die('source/post.json already exists')
    wj(f, {'_about': 'Post copy for this video. Written from the approved script; every number must be in the facts sheet. The user reads it before saying OK to publish.',
           'platforms': {'instagram': {'caption': 'TODO first line = the promise of the video, in 125 characters or fewer\n\nTODO 2-4 short lines of value\n\nTODO the IP call to action', 'hashtags': ['TODO']},
                         'youtube': {'title': 'TODO up to 70 characters', 'description': 'TODO', 'tags': ['TODO']},
                         'facebook': {'caption': 'TODO', 'hashtags': ['TODO']}}})
    print('wrote ' + f)
elif cmd == 'check':
    V, IP, PR, vid, ip, pr = ctx(sys.argv[2]); bad, p = post_check(V, IP, PR)
    if bad: print('POST COPY CHECK FAILED:'); [print(' - ' + b) for b in bad]; sys.exit(1)
    print(f"post copy ok: {', '.join(p['platforms'])}")
elif cmd == 'prep':
    V, IP, PR, vid, ip, pr = ctx(sys.argv[2]); sha = gate(V); bad, p = post_check(V, IP, PR)
    if bad: print('POST COPY CHECK FAILED:'); [print(' - ' + b) for b in bad]; sys.exit(1)
    plan = rj(os.path.join(IP, 'plan.json')); base, _, lang = vid.partition('.')
    n = next((t['n'] for t in plan.get('topics', []) if t['slug'] == base), 0)
    P = pkg_dir(V, vid, ip, pr); os.makedirs(P, exist_ok=True)
    k = 1 + len([f for f in os.listdir(P) if f.endswith('.mp4')]); old = rj(os.path.join(P, 'package.json'))
    if old.get('film_sha256') == sha: name = old['file']
    else: name = f"{pr}-{ip}-e{n:02d}-{base}{'-' + lang if lang else ''}-v{k}.mp4"; shutil.copy(os.path.join(V, 'out', 'film.mp4'), os.path.join(P, name))
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', o.get('cover', '1.0'), '-i', os.path.join(V, 'out', 'film.mp4'), '-frames:v', '1', '-q:v', '2', os.path.join(P, 'cover.jpg')], check=True)
    shutil.copy(os.path.join(V, 'source', 'post.json'), os.path.join(P, 'post.json'))
    for f in ('report.md', 'rights.md'): shutil.copy(os.path.join(V, 'qa', f), os.path.join(P, 'qa_' + f)) if os.path.isfile(os.path.join(V, 'qa', f)) else None
    wj(os.path.join(P, 'package.json'), {'video': os.path.relpath(V, os.path.join(ROOT, 'projects')), 'file': name, 'film_sha256': sha, 'episode': n, 'language': lang or 'default', 'spec': '1080x1920, 30 fps, H.264 + AAC, -14 LUFS', 'cover': 'cover.jpg', 'prepared': str(datetime.date.today())})
    ok = os.path.join(P, 'PUBLISH_OK')
    if os.path.isfile(ok) and pkg_sha(P) not in rd(ok): os.remove(ok); print('the package changed: the earlier OK to publish was removed')
    print(f'package ready: {P}/{name}\nShow the user the film, cover.jpg and post.json; only after their yes: publish.py ok <video> "<their words>"')
elif cmd == 'ok':
    V, IP, PR, vid, ip, pr = ctx(sys.argv[2]); P = pkg_dir(V, vid, ip, pr); words = pos[0] if pos else ''
    if not os.path.isfile(os.path.join(P, 'package.json')): die('no package: publish.py prep first')
    if rj(os.path.join(P, 'package.json'))['film_sha256'] != film_sha(V): die('the film changed after the package was made: prep again')
    if len(words) < 2: die("give the user's own words")
    open(os.path.join(P, 'PUBLISH_OK'), 'w', encoding='utf-8').write(f'{pkg_sha(P)} OK to publish, the user on {datetime.date.today()}: "{words}"\n'); print('OK to publish recorded for package ' + pkg_sha(P))
elif cmd in ('schedule-init', 'cadence', 'calendar', 'dry-run'):
    pr = sys.argv[2]; F = os.path.join(ROOT, 'projects', pr, 'schedule.json'); S = rj(F)
    if cmd == 'schedule-init':
        if S: die('schedule.json exists')
        wj(F, {'_about': 'Publishing calendar of this project (publish.py). Nothing here is sent anywhere until an upload tool exists and the user has said OK per video.', 'timezone': o.get('tz', 'Asia/Kolkata'), 'cadence': {}, 'queue': []}); print('created ' + F); sys.exit(0)
    if not S: die('no schedule.json: publish.py schedule-init first')
    if cmd == 'cadence':
        ip = pos[0]; days = [d.strip().lower() for d in o.get('days', '').split(',') if d.strip()]; pl = [x.strip() for x in o.get('platforms', '').split(',') if x.strip()]
        if not days or any(d not in DAYS for d in days) or not re.fullmatch(r'\d\d:\d\d', o.get('time', '')) or not pl: die('--days mon,wed --time HH:MM --platforms instagram,youtube')
        S['cadence'][ip] = {'days': days, 'time': o['time'], 'platforms': pl}; wj(F, S); print(f'{ip}: {", ".join(days)} at {o["time"]} {S["timezone"]} on {", ".join(pl)}')
    elif cmd == 'calendar':
        for q in sorted(S['queue'], key=lambda q: q['at']): print(f"{q['at']} {S['timezone']}  {q['platform']:10} {q['video']}  [{q['status']}]")
        print(f"{len(S['queue'])} slots · cadence: " + ('; '.join(f"{k}: {','.join(v['days'])} {v['time']}" for k, v in S['cadence'].items()) or 'none set'))
    else:
        nxt = sorted([q for q in S['queue'] if q['status'] == 'planned'], key=lambda q: q['at'])
        if not nxt: print('nothing is scheduled'); sys.exit(0)
        q = nxt[0]; V = os.path.join(ROOT, 'projects', q['video']); _, IP, PR, vid, ip, pr2 = ctx(V); P = pkg_dir(V, vid, ip, pr2); pk = rj(os.path.join(P, 'package.json')); post = rj(os.path.join(P, 'post.json')).get('platforms', {}).get(q['platform'], {})
        okf = rd(os.path.join(P, 'PUBLISH_OK'))
        print(f"DRY RUN (nothing is sent; no upload tool exists yet)\nwhen:     {q['at']} {S['timezone']}\nplatform: {q['platform']}\nfile:     {os.path.join(P, pk.get('file', '?'))}\ncover:    {os.path.join(P, 'cover.jpg')}\nuser OK:  {'yes: ' + okf.strip() if pkg_sha(P) in okf else 'MISSING or out of date: this would be refused'}")
        for k, v in post.items(): print(f'{k}: {v if not isinstance(v, list) else " ".join(v)}')
elif cmd == 'slot':
    V, IP, PR, vid, ip, pr = ctx(sys.argv[2]); P = pkg_dir(V, vid, ip, pr); F = os.path.join(PR, 'schedule.json'); S = rj(F)
    if not S or ip not in S.get('cadence', {}): die(f'no cadence for {ip}: publish.py schedule-init / cadence first')
    if pkg_sha(P) not in rd(os.path.join(P, 'PUBLISH_OK')): die('the user has not said OK to publish this package (publish.py ok ... only on their word)')
    c = S['cadence'][ip]; rel = os.path.relpath(V, os.path.join(ROOT, 'projects')); day = datetime.date.today() + datetime.timedelta(days=1); made = []
    for pl in c['platforms']:
        if any(q['video'] == rel and q['platform'] == pl for q in S['queue']): continue
        taken = {q['at'] for q in S['queue'] if q['platform'] == pl}; d = day
        while DAYS[d.weekday()] not in c['days'] or f'{d} {c["time"]}' in taken: d += datetime.timedelta(days=1)
        S['queue'].append({'video': rel, 'platform': pl, 'at': f'{d} {c["time"]}', 'status': 'planned'}); made.append(f'{pl} {d} {c["time"]}')
    wj(F, S); print('scheduled: ' + ('; '.join(made) or 'already in the queue') + '  (nothing is uploaded: no upload tool yet)')
else: print(__doc__)
