#!/usr/bin/env python3
"""Images and other outside assets of one video: licence log, cut-out, print treatments.   (skill production)
  assets.py add <video_dir> <file> --source <URL or "own"> --licence <id> [--author "..."] [--note "..."]
        copies the file into assets/ and logs it in assets/ASSETS.json.  Licence ids:
        own (we drew or shot it) · brand (the brand's own file) · cc0 · public-domain · cc-by (author required; credit goes in the post copy) ·
        unsplash · pexels · pixabay (their free licences).   Anything else (stock with a fee, "found on Google", unknown, AI from a paid tool) is refused.
  assets.py cutout <video_dir> <asset file> [name.png]      subject cut-out, transparent PNG (macOS Vision, on-device)
  assets.py treat  <video_dir> <asset file> halftone|duotone|keyline [name.png]   print-style treatments for the paper-collage look
  assets.py check  <video_dir>      every file in assets/ and every outside file film.html uses must be in the log (qa.py runs this)
Derived files (cut-outs, treatments) inherit the licence of the file they were made from."""
import sys, os, re, json, shutil, subprocess, datetime
T = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.abspath(os.path.join(T, '..', '..', '..'))
OK = ('own', 'brand', 'cc0', 'public-domain', 'cc-by', 'unsplash', 'pexels', 'pixabay')
def die(m): print('error: ' + m); sys.exit(1)
if len(sys.argv) < 3: print(__doc__); sys.exit(1)
cmd, V = sys.argv[1], os.path.abspath(sys.argv[2]); A = os.path.join(V, 'assets'); LOG = os.path.join(A, 'ASSETS.json')
rest = sys.argv[3:]; o, pos, i = {}, [], 0
while i < len(rest):
    if rest[i].startswith('--'): o[rest[i][2:]] = rest[i + 1]; i += 2
    else: pos.append(rest[i]); i += 1
load = lambda: json.load(open(LOG, encoding='utf-8')) if os.path.isfile(LOG) else []
def save(L): os.makedirs(A, exist_ok=True); open(LOG, 'w', encoding='utf-8').write(json.dumps(L, indent=2, ensure_ascii=False) + '\n')
def entry(L, name): return next((e for e in L if e['file'] == name), None)

def check():
    L = load(); logged = {e['file'] for e in L}; bad = []
    files = [f for f in (os.listdir(A) if os.path.isdir(A) else []) if not f.startswith('.') and f != 'ASSETS.json']
    for f in files:
        if f not in logged: bad.append(f'assets/{f} has no licence entry (assets.py add ...)')
    for e in L:
        if e['licence'] not in OK: bad.append(f"assets/{e['file']}: licence \"{e['licence']}\" is not allowed")
        if e['licence'] == 'cc-by' and not e.get('author'): bad.append(f"assets/{e['file']}: cc-by needs the author's name")
    html = open(os.path.join(V, 'film.html'), encoding='utf-8').read() if os.path.isfile(os.path.join(V, 'film.html')) else ''
    refs = set(re.findall(r'(?:src|href)\s*=\s*["\']([^"\']+)', html)) | set(re.findall(r'url\(\s*["\']?([^"\')]+)', html))
    for r in sorted(refs):
        if r.startswith(('data:', '#', 'node_modules/', '../style.css', '../ip.js')) or r in ('tik.css', 'tik.js', 'clip.js'): continue
        if re.match(r'https?://', r): bad.append(f'film.html loads a remote file ({r[:60]}): download it and log it'); continue
        full = os.path.normpath(os.path.join(V, r))
        if full.startswith(os.path.join(os.path.dirname(os.path.dirname(V)), 'brand')) or '/brand/' in full: continue     # the project's own logo
        if os.path.dirname(full) == os.path.dirname(V) or '/scenes/' in full: continue                                    # IP kit files
        if full.startswith(A + os.sep):
            if os.path.basename(full) not in logged: bad.append(f'film.html uses {r} with no licence entry')
        elif re.search(r'\.(png|jpe?g|webp|gif|svg|mp4|mov|webm|mp3|wav|woff2?|ttf|otf)$', r, re.I): bad.append(f'film.html uses {r} from outside assets/: copy it in with assets.py add')
    return bad, L

if cmd == 'add':
    src = pos[0]
    for k in ('source', 'licence'):
        if k not in o: die(f'--{k} is required')
    if o['licence'] not in OK: die('licence must be one of: ' + ', '.join(OK) + '. Paid stock, unknown origin and "found online" are not allowed (free-only rule).')
    if o['licence'] == 'cc-by' and not o.get('author'): die('cc-by needs --author')
    if not os.path.isfile(src): die('file not found')
    os.makedirs(A, exist_ok=True); name = os.path.basename(src)
    if os.path.abspath(src) != os.path.join(A, name): shutil.copy(src, os.path.join(A, name))
    L = [e for e in load() if e['file'] != name]
    L.append({'file': name, 'source': o['source'], 'licence': o['licence'], 'author': o.get('author', ''), 'note': o.get('note', ''), 'added': str(datetime.date.today())}); save(L)
    print(f'logged assets/{name} ({o["licence"]})')
elif cmd in ('cutout', 'treat'):
    L = load(); name = os.path.basename(pos[0]); e = entry(L, name)
    if not e: die(f'{name} is not in the licence log: assets.py add it first')
    src = os.path.join(A, name); kind = 'cutout' if cmd == 'cutout' else pos[1]
    outn = (pos[1] if cmd == 'cutout' and len(pos) > 1 else pos[2] if cmd == 'treat' and len(pos) > 2 else f'{os.path.splitext(name)[0]}_{kind}.png'); dst = os.path.join(A, outn)
    if cmd == 'cutout':
        r = subprocess.run(['swift', os.path.join(T, 'cutout.swift'), src, dst], capture_output=True, text=True)
        if r.returncode: die((r.stdout + r.stderr).strip()[-300:])
    else:
        py = os.path.join(ROOT, '.venv', 'bin', 'python')
        r = subprocess.run([py, os.path.join(T, 'treat.py'), src, dst, kind], capture_output=True, text=True)
        if r.returncode: die((r.stdout + r.stderr).strip()[-300:])
    L = [x for x in L if x['file'] != outn] + [{**e, 'file': outn, 'note': f'{kind} of {name}', 'added': str(datetime.date.today())}]; save(L)
    print(f'wrote assets/{outn} (licence inherited from {name}: {e["licence"]})')
elif cmd == 'check':
    bad, L = check()
    if bad: print('ASSETS CHECK FAILED:'); [print(' - ' + b) for b in bad]; sys.exit(1)
    print(f'assets ok: {len(L)} logged files' + (' · credits needed: ' + '; '.join(f"{e['author']} ({e['source']})" for e in L if e['licence'] == 'cc-by') if any(e['licence'] == 'cc-by' for e in L) else ''))
else: print(__doc__)
