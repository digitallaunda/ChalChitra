#!/usr/bin/env python3
"""Project / IP branding for ChalChitra (skill: ip-brand).

Layout:  projects/<project>/brand.json                     project-level branding (logo, tag, end card, default voice)
         projects/<project>/<ip>/ip.json, style.css, ...    IP-level branding (look, fonts, voice override, music, captions)
         projects/<project>/<ip>/<video>/film.html          a video; links ../style.css and ../ip.js

  brand.py get <video_or_ip_dir> <dotted.key>      merged value (ip.json overrides brand.json), e.g. voice.voice, music
  brand.py check <video_dir>                       verify film.html follows the IP (exit 1 + reasons if not)
  brand.py check-content <film.html path>          same check on content read from stdin (used by the guard hook)

SOP commands (skill ip-brand):
  brand.py presets                                  list style presets (toolkit/video-kit/ip-presets/)
  brand.py list                                     all projects and IPs with lock state
  brand.py new-project <slug> --name N --logo FILE [--tag T] [--tagline "..."] [--url U] [--audience "..."] [--voice hindi|english|record]
  brand.py new-ip <project> <slug> --name N --preset P --about "..." [--tag T] [--music A|B|LUX|TECH] [--voice hindi|english|record]
                                                    [--color var=#hex ...]   e.g. --color accent=#ff5a1f --color bg=#101418
  brand.py proof <project> <ip>                     render a proof sheet (first frame + end card) to <ip>/proof.png
  brand.py lock|unlock <project> [<ip>]             lock after the user approves; unlock only on the user's explicit request
  brand.py confirm-data <project> <ip>              record that the USER confirmed the IP's data.json (an IP cannot be locked before)
  brand.py new-preset <name> --from <preset> --look "..."     start a new look from an existing one (then edit its 5 files)
  brand.py preset-check <name>                      validate a preset and render its proof to ip-presets/<name>/proof.png
  brand.py drift                                    which IPs run an older ip.js / starter than their preset, and which videos hold older kit files
  brand.py refresh <project> <ip>                   copy the preset's current ip.js into an UNLOCKED IP (then proof, show the user, lock)
  brand.py refresh-video <video_dir>                give a video that has no approved film the kit's current tik.js, tik.css, clip.js
Intake for a new brand: tools/brand_intake.py <url> <out_dir> (draft for the user).
"""
import sys, os, re, json

def find_ip(start):
    d = os.path.abspath(start)
    for _ in range(4):
        if os.path.isfile(os.path.join(d, 'ip.json')): return d
        d = os.path.dirname(d)
    return None

def load(start):
    ipdir = find_ip(start)
    if not ipdir: return None, None, {}
    ip = json.load(open(os.path.join(ipdir, 'ip.json'), encoding='utf-8'))
    bp = os.path.join(os.path.dirname(ipdir), 'brand.json')
    brand = json.load(open(bp, encoding='utf-8')) if os.path.isfile(bp) else {}
    merged = {**brand, **ip, 'voice': {**brand.get('voice', {}), **ip.get('voice', {})}}
    return ipdir, brand, merged

def hexes(text):
    out = set()
    for h in re.findall(r'#([0-9a-fA-F]{3}|[0-9a-fA-F]{6})\b', text):
        h = h.lower(); out.add('#' + (''.join(c * 2 for c in h) if len(h) == 3 else h))
    return out

def check(film_path, content, full=True):
    ipdir, brand, m = load(os.path.dirname(film_path))
    if not ipdir: return []                                   # not inside an IP: nothing to enforce
    css = open(os.path.join(ipdir, 'style.css'), encoding='utf-8').read()
    allowed = hexes(css) | hexes(json.dumps(m))
    bad = []
    extra = sorted(hexes(content) - allowed)
    if extra: bad.append(f'colours not in the IP palette: {", ".join(extra)} (use the CSS variables from ../style.css)')
    fonts = {f.lower() for f in m.get('fonts', [])}
    used = {x for x in re.findall(r'font(?:-family)?\s*:[^;{}]*?[\'"]([^\'"]+)[\'"]', content)}
    wrong = sorted(u for u in used if u.lower() not in fonts)
    if wrong: bad.append(f'fonts not in the IP: {", ".join(wrong)} (allowed: {", ".join(m.get("fonts", []))})')
    if re.search(r'fonts\.googleapis\.com|@font-face', content): bad.append('do not load fonts in film.html; fonts come from ../style.css')
    ch = m.get('character') or 'none'
    if ch == 'none' and re.search(r'id=["\']char|class=["\'][^"\']*\bcharacter\b|assets/character', content):
        bad.append('this IP has no character (ip.json "character": "none"); a host or character needs the user to add one to the IP first')
    if full:
        if '../style.css' not in content: bad.append('film.html must link ../style.css (the IP style)')
        if '../ip.js' not in content: bad.append('film.html must load ../ip.js (captions, end card, finish layer)')
        if 'IP.endcard(' not in content: bad.append('film.html must end with IP.endcard(...) (project end card)')
        if 'id="tag"' not in content: bad.append('film.html must keep the brand tag (#tag)')
    return bad

KIT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ROOT = os.path.dirname(os.path.dirname(KIT)); PROJ = os.path.join(ROOT, 'projects'); PRESETS = os.path.join(KIT, 'ip-presets')
VOICES = {'hindi': {'engine': 'edge', 'voice': 'hi-IN-MadhurNeural', 'rate': '+10%', 'hook_rate': '+25%', 'fx': 0},
          'english': {'engine': 'chatterbox', 'lang': 'en', 'cfg_weight': 0.4, 'exaggeration': 0.45},
          'record': {'engine': 'record'}}
COMPLIANCE = {'_about': 'Project compliance rules (script.py and qa.py enforce them). Edit with the user.',
    'disclaimers': {'legal': 'सामान्य जानकारी. कानूनी सलाह नहीं.', 'finance': 'सामान्य जानकारी. निवेश सलाह नहीं.', 'market': 'Rates बदलते रहते हैं. Date देखें.'},
    'banned': ['guaranteed', 'guarantee', 'गारंटी', 'pakka profit', 'पक्का मुनाफ़ा', 'assured return', 'risk-free', 'risk free', 'no risk', '100% safe', 'double ho jayega', 'दुगना'],
    'sensitive': ['religion', 'caste', 'politics', 'named builder with a negative claim (needs the user\'s explicit OK)']}
SLUG = re.compile(r'^[a-z0-9][a-z0-9-]*$')

def opts(argv, multi=('color',)):
    o, pos, i = {}, [], 0
    while i < len(argv):
        if argv[i].startswith('--'):
            k = argv[i][2:]; v = argv[i + 1]; i += 2
            if k in multi: o.setdefault(k, []).append(v)
            else: o[k] = v
        else: pos.append(argv[i]); i += 1
    return pos, o

def die(m): print('error: ' + m); sys.exit(1)
def wjson(p, d): open(p, 'w', encoding='utf-8').write(json.dumps(d, indent=2, ensure_ascii=False) + '\n')
def rjson(p): return json.load(open(p, encoding='utf-8'))

def new_project(argv):
    import shutil
    (slug,), o = opts(argv)
    if not SLUG.match(slug): die('slug: lowercase letters, digits, hyphens')
    d = os.path.join(PROJ, slug)
    if os.path.exists(os.path.join(d, 'brand.json')): die(f'{slug} already has brand.json')
    for k in ('name', 'logo'):
        if k not in o: die(f'--{k} is required (the real logo file from the brand; never redraw one)')
    if not os.path.isfile(o['logo']): die('logo file not found: ' + o['logo'])
    os.makedirs(os.path.join(d, 'brand'), exist_ok=True)
    logo = 'brand/logo' + os.path.splitext(o['logo'])[1].lower(); shutil.copy(o['logo'], os.path.join(d, logo))
    wjson(os.path.join(d, 'brand.json'), {'name': o['name'], 'tag': o.get('tag', o['name'].upper()), 'tagline': o.get('tagline', ''),
          'url': o.get('url', ''), 'logo': logo, 'logo_alt': o.get('logo-alt', o['name']), 'voice': VOICES[o.get('voice', 'hindi')],
          'audience': o.get('audience', ''), 'locked': False})
    if not logo.endswith('.svg'):
        import subprocess
        w = re.findall(r'pixelWidth: (\d+)', subprocess.run(['sips', '-g', 'pixelWidth', os.path.join(d, logo)], capture_output=True, text=True).stdout)
        if w and int(w[0]) < 512: print(f'WARNING: logo is only {w[0]} px wide. Ask the brand for an SVG or a >= 512 px file (it is scaled up on the end card).')
    wjson(os.path.join(d, 'compliance.json'), COMPLIANCE)
    print(f'created project {slug}: {d}/brand.json  (next: brand.py new-ip {slug} <ip> --name ... --preset ... --about "...")')

def new_ip(argv):
    import shutil, datetime
    (project, slug), o = opts(argv)
    if not SLUG.match(slug): die('slug: lowercase letters, digits, hyphens')
    pd = os.path.join(PROJ, project); d = os.path.join(pd, slug)
    if not os.path.isfile(os.path.join(pd, 'brand.json')): die(f'project {project} has no brand.json (brand.py new-project first)')
    if os.path.exists(d): die(f'{d} exists')
    for k in ('name', 'preset', 'about'):
        if k not in o: die(f'--{k} is required')
    ps = os.path.join(PRESETS, o['preset'])
    if not os.path.isdir(ps): die('unknown preset; see: brand.py presets')
    brand = rjson(os.path.join(pd, 'brand.json')); tag = o.get('tag', o['name'].upper())
    os.makedirs(os.path.join(d, 'scenes'))
    sub = {'IP_NAME': o['name'], 'BRAND': brand['name'], 'ABOUT': o['about'], 'TAG': f"{brand['tag']} · {tag}", 'DATE': str(datetime.date.today())}
    for f in ('style.css', 'ip.js', 'STYLE.md', 'starter.html'):
        s = open(os.path.join(ps, f), encoding='utf-8').read()
        keys = ('IP_NAME', 'ABOUT', 'DATE') if f == 'starter.html' else sub      # starter keeps {{BRAND}}, {{TAG}}... for new.sh
        for k in keys: s = s.replace('{{' + k + '}}', sub[k])
        if f == 'STYLE.md': s = s.replace('{{BRAND}}', sub['BRAND']).replace('{{TAG}}', sub['TAG'])
        if f == 'style.css':
            for c in o.get('color', []):
                var, val = c.split('=', 1)
                s, n = re.subn(r'(--' + re.escape(var) + r'\s*:)\s*[^;]+;', lambda m: m.group(1) + val + ';', s, count=1)
                if not n: die(f'preset {o["preset"]} has no colour variable --{var}')
        open(os.path.join(d, f), 'w', encoding='utf-8').write(s)
    ip = rjson(os.path.join(ps, 'ip.json'))
    ip = {'name': o['name'], 'tag': tag, 'about': o['about'], **ip, 'music': o.get('music', ip.get('music', 'TECH')),
          'voice': VOICES[o['voice']] if 'voice' in o else {}, 'locked': False}
    wjson(os.path.join(d, 'ip.json'), ip)
    wjson(os.path.join(d, 'data.json'), {'_about': 'What every episode of this IP must have before a script is written (skill research-intake). Edit before locking.',
          'fields': [{'key': 'core_claim', 'label': 'The one main point of the episode', 'required': True},
                     {'key': 'proof', 'label': 'A number or concrete example that proves it', 'required': True}],
          'allowed_tiers': [1, 2, 3], 'min_sources_for_tier3_numbers': 2, 'topic_sources': []})
    open(os.path.join(d, 'scenes', 'README.md'), 'w').write(f"# {o['name']} scene library\nReusable pieces from earlier episodes. Copy a piece here as `<name>.html` with a 2-line note. Use only the variables in `../style.css`.\n")
    print(f'created IP {project}/{slug} from preset {o["preset"]}  (next: brand.py proof {project} {slug}, show the user, then brand.py lock {project} {slug})')

def proof(argv):
    import subprocess, shutil
    (project, slug), _ = opts(argv); d = os.path.join(PROJ, project, slug); v = os.path.join(d, '_proof')
    shutil.rmtree(v, ignore_errors=True)
    subprocess.run([os.path.join(KIT, 'tools', 'new.sh'), project, slug, '_proof'], check=True, capture_output=True)
    try:
        bad = check(os.path.join(v, 'film.html'), open(os.path.join(v, 'film.html'), encoding='utf-8').read())
        if bad: die('starter breaks its own IP: ' + '; '.join(bad))
        st = os.path.join(v, 'out', 'stills'); os.makedirs(st)
        subprocess.run(['node', '../../render.mjs', 'x', 'stills'], cwd=st, check=True, env={**os.environ, 'TIMES': '0.6,5', 'DUR': '6.5', 'HTML': '../../film.html'})
        out = os.path.join(d, 'proof.png')
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', 'still_0.6.png', '-i', 'still_5.png', '-filter_complex', '[0]scale=540:960[a];[1]scale=540:960[b];[a][b]hstack', out], cwd=st, check=True)
        print('proof sheet: ' + out + '  (left: first frame with tag, headline, caption; right: end card)')
    finally:
        shutil.rmtree(v, ignore_errors=True)

def set_lock(argv, state):
    pos, _ = opts(argv); f = os.path.join(PROJ, pos[0], 'brand.json') if len(pos) == 1 else os.path.join(PROJ, pos[0], pos[1], 'ip.json')
    if state and len(pos) == 2:
        dj = os.path.join(PROJ, pos[0], pos[1], 'data.json')
        if os.path.isfile(dj) and not rjson(dj).get('confirmed'): die('data.json is not confirmed by the user. Show it, and after the OK: brand.py confirm-data ' + ' '.join(pos))
    j = rjson(f); j['locked'] = state; wjson(f, j); print(('locked ' if state else 'UNLOCKED ') + os.path.relpath(f, ROOT))

def confirm_data(argv):
    import datetime
    (project, slug), _ = opts(argv); f = os.path.join(PROJ, project, slug, 'data.json'); j = rjson(f)
    j['confirmed'] = f'user, {datetime.date.today()}'; j['_about'] = re.sub(r'^DRAFT[^.]*\.\s*', '', j.get('_about', '')); wjson(f, j); print('data spec confirmed: ' + os.path.relpath(f, ROOT))

PRESET_FILES = ('ip.json', 'style.css', 'ip.js', 'starter.html', 'STYLE.md')
def new_preset(argv):
    import shutil
    (name,), o = opts(argv); src = os.path.join(PRESETS, o.get('from', '')); d = os.path.join(PRESETS, name)
    if not SLUG.match(name) or os.path.exists(d): die('preset name must be a new slug')
    if not os.path.isdir(src) or 'look' not in o: die('--from <existing preset> and --look "<one line>" are required')
    os.makedirs(d)
    for f in PRESET_FILES: shutil.copy(os.path.join(src, f), os.path.join(d, f))
    j = rjson(os.path.join(d, 'ip.json')); j['preset'] = name; j['look'] = o['look']; wjson(os.path.join(d, 'ip.json'), j)
    print(f'created preset {name} from {o["from"]}. Edit style.css (variables in :root), ip.js, starter.html, STYLE.md, then: brand.py preset-check {name}')

def preset_check(argv):
    import shutil, subprocess
    (name,), _ = opts(argv); d = os.path.join(PRESETS, name); bad = []
    for f in PRESET_FILES:
        if not os.path.isfile(os.path.join(d, f)): bad.append('missing ' + f)
    if bad: die('; '.join(bad))
    rd = lambda f: open(os.path.join(d, f), encoding='utf-8').read()
    j = rjson(os.path.join(d, 'ip.json')); css, st, js = rd('style.css'), rd('starter.html'), rd('ip.js')
    for k in ('preset', 'look', 'fonts', 'music', 'captions'):
        if not j.get(k): bad.append(f'ip.json needs "{k}"')
    if j.get('preset') != name: bad.append('ip.json "preset" must equal the folder name')
    if j.get('music') not in ('A', 'B', 'LUX', 'TECH'): bad.append('music must be A, B, LUX or TECH')
    if not re.search(r':root\s*{[^}]*--[a-z-]+\s*:\s*#', css): bad.append('style.css must define its colours as variables in :root')
    for k in ('{{BRAND}}', '{{TAG}}', '{{LOGO}}', '{{URL}}'):
        if k not in st: bad.append(f'starter.html must keep {k}')
    for k in ('../style.css', '../ip.js', 'id="tag"', 'id="cap"', 'id="end"', 'IP.endcard(', 'IP.captions('):
        if k not in st: bad.append(f'starter.html must contain {k}')
    for k in ('timing(', 'captions(', 'endcard(', 'finish('):
        if k not in js: bad.append(f'ip.js must define IP.{k[:-1]}')
    for f in j.get('fonts', []):
        if f.lower() not in css.lower(): bad.append(f'font "{f}" is listed in ip.json but not loaded in style.css')
    if '{{IP_NAME}}' not in rd('STYLE.md'): bad.append('STYLE.md must keep {{IP_NAME}}')
    if bad: print('PRESET CHECK FAILED:'); [print(' - ' + b) for b in bad]; sys.exit(1)
    pr = next((p for p in sorted(os.listdir(PROJ)) if os.path.isfile(os.path.join(PROJ, p, 'brand.json'))), None)
    if not pr: die('static checks ok, but a proof needs one existing project (for its logo)')
    tmp = 'zz-presetcheck'; shutil.rmtree(os.path.join(PROJ, pr, tmp), ignore_errors=True)
    try:
        new_ip([pr, tmp, '--name', 'Preset check', '--preset', name, '--about', 'proof of the preset']); proof([pr, tmp])
        shutil.copy(os.path.join(PROJ, pr, tmp, 'proof.png'), os.path.join(d, 'proof.png'))
    finally: shutil.rmtree(os.path.join(PROJ, pr, tmp), ignore_errors=True)
    print(f'preset {name} ok. Proof: {os.path.join(d, "proof.png")} (show the user before any IP uses it)')

def _render(ps, f, ipdir):
    ip = rjson(os.path.join(ipdir, 'ip.json')); brand = rjson(os.path.join(os.path.dirname(ipdir), 'brand.json'))
    s = open(os.path.join(ps, f), encoding='utf-8').read()
    for k, v in {'IP_NAME': ip['name'], 'BRAND': brand['name'], 'ABOUT': ip.get('about', ''), 'TAG': f"{brand['tag']} · {ip['tag']}"}.items():
        if f == 'starter.html' and k in ('BRAND', 'TAG'): continue
        s = s.replace('{{' + k + '}}', v)
    return s
_strip = lambda s: re.sub(r'\{\{DATE\}\}|\d{4}-\d\d-\d\d', '', s)

def drift():
    import hashlib, glob
    h = lambda p: hashlib.sha1(open(p, 'rb').read()).hexdigest() if os.path.isfile(p) else None
    n = 0
    for i in sorted(glob.glob(os.path.join(PROJ, '*', '*', 'ip.json'))):
        d = os.path.dirname(i); j = rjson(i); ps = os.path.join(PRESETS, j.get('preset', ''))
        if not os.path.isdir(ps): print(f'{os.path.relpath(d, PROJ)}: preset "{j.get("preset")}" no longer exists'); n += 1; continue
        behind = [f for f in ('ip.js', 'starter.html') if _strip(_render(ps, f, d)) != _strip(open(os.path.join(d, f), encoding='utf-8').read())]
        if behind:
            n += 1; print(f"{os.path.relpath(d, PROJ)}: differs from preset {j['preset']} in {', '.join(behind)}" + ('  [locked: the user must ask for the refresh]' if j.get('locked') else f'  -> brand.py refresh {os.path.relpath(d, PROJ).replace(os.sep, " ")}'))
        for v in sorted(glob.glob(os.path.join(d, '*', 'film.html'))):
            vd = os.path.dirname(v); old = [f for f in ('tik.js', 'tik.css', 'clip.js') if h(os.path.join(vd, f)) != h(os.path.join(KIT, 'lib', f))]
            if old:
                n += 1; built = os.path.isfile(os.path.join(vd, 'out', 'film.mp4'))
                print(f"  {os.path.relpath(vd, PROJ)}: older kit files ({', '.join(old)})" + (' · film already built with them: it stays as it is unless rebuilt' if built else f' -> brand.py refresh-video {vd}'))
    print(f'{n} places differ from the current toolkit' if n else 'every IP and video matches the current toolkit')

def refresh(argv):
    (project, slug), _ = opts(argv); d = os.path.join(PROJ, project, slug); j = rjson(os.path.join(d, 'ip.json'))
    if j.get('locked'): die('this IP is locked. Only on the user\'s explicit request: brand.py unlock, refresh, proof, show the user, lock')
    open(os.path.join(d, 'ip.js'), 'w', encoding='utf-8').write(_render(os.path.join(PRESETS, j['preset']), 'ip.js', d))
    print(f'ip.js of {project}/{slug} now matches preset {j["preset"]}. style.css and starter.html were not touched. Next: brand.py proof {project} {slug}')

def refresh_video(argv):
    import shutil
    vd = os.path.abspath(argv[0])
    if os.path.isfile(os.path.join(vd, 'qa', 'APPROVED')): die('this video has an approved film: its kit files stay frozen')
    for f in ('tik.js', 'tik.css', 'clip.js'): shutil.copy(os.path.join(KIT, 'lib', f), os.path.join(vd, f))
    print('kit files refreshed in ' + vd + ' (a film built earlier must be built and checked again)')

def listing():
    for pr in sorted(os.listdir(PROJ)):
        b = os.path.join(PROJ, pr, 'brand.json')
        if not os.path.isfile(b): continue
        bj = rjson(b); print(f"{pr}  ({bj['name']})  {'locked' if bj.get('locked') else 'open'}")
        for ip in sorted(os.listdir(os.path.join(PROJ, pr))):
            f = os.path.join(PROJ, pr, ip, 'ip.json')
            if os.path.isfile(f):
                j = rjson(f); vids = [x for x in os.listdir(os.path.dirname(f)) if os.path.isfile(os.path.join(os.path.dirname(f), x, 'film.html'))]
                dj = os.path.join(os.path.dirname(f), 'data.json'); dc = '' if os.path.isfile(dj) and rjson(dj).get('confirmed') else '  DATA SPEC NOT CONFIRMED BY USER'
                print(f"  └ {ip}  ({j['name']}, preset {j.get('preset', '?')}, music {j.get('music')}, character {j.get('character', 'none')})  {'locked' if j.get('locked') else 'open'}  videos: {len(vids)}{dc}")

if __name__ == '__main__':
    cmd = sys.argv[1] if len(sys.argv) > 1 else ''
    if cmd == 'get':
        _, _, m = load(sys.argv[2]); v = m
        for k in sys.argv[3].split('.'): v = v.get(k, '') if isinstance(v, dict) else ''
        print(v if not isinstance(v, (dict, list)) else json.dumps(v))
    elif cmd in ('check', 'check-content'):
        if cmd == 'check':
            p = os.path.join(sys.argv[2], 'film.html'); content = open(p, encoding='utf-8').read(); full = True
        else:
            p = sys.argv[2]; content = sys.stdin.read(); full = len(sys.argv) > 3 and sys.argv[3] == 'full'
        bad = check(p, content, full)
        if bad:
            print('BRAND CHECK FAILED (' + os.path.basename(find_ip(os.path.dirname(p)) or '') + '):'); [print(' - ' + b) for b in bad]; sys.exit(1)
        print('brand check ok')
    elif cmd == 'presets':
        for p in sorted(os.listdir(PRESETS)):
            j = rjson(os.path.join(PRESETS, p, 'ip.json')); css = open(os.path.join(PRESETS, p, 'style.css')).read()
            print(f"{p}: {j['look']}\n   colour variables: {', '.join(re.findall(r'--([a-z-]+):\s*#', css))}   fonts: {', '.join(j['fonts'])}   music: {j['music']}")
    elif cmd == 'list': listing()
    elif cmd == 'new-project': new_project(sys.argv[2:])
    elif cmd == 'new-ip': new_ip(sys.argv[2:])
    elif cmd == 'proof': proof(sys.argv[2:])
    elif cmd == 'lock': set_lock(sys.argv[2:], True)
    elif cmd == 'unlock': set_lock(sys.argv[2:], False)
    elif cmd == 'confirm-data': confirm_data(sys.argv[2:])
    elif cmd == 'drift': drift()
    elif cmd == 'refresh': refresh(sys.argv[2:])
    elif cmd == 'refresh-video': refresh_video(sys.argv[2:])
    elif cmd == 'new-preset': new_preset(sys.argv[2:])
    elif cmd == 'preset-check': preset_check(sys.argv[2:])
    else: print(__doc__)
