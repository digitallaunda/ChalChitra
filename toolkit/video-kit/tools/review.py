#!/usr/bin/env python3
"""The user's part of the quality gate (layer 3) and the learning loop.
  review.py form <video_dir>                       write qa/REVIEW_FORM.md: what to look at, what to judge, every open warning
  review.py approve <video_dir> "<the user's words>"   ONLY after the user said yes to THIS film, with the words they used.
                                                   Writes qa/APPROVED (film sha + date + words). Refuses unless automatic QA and the
                                                   independent review passed for the same film file. Never run it on your own judgement.
  review.py reject <video_dir> "<what the user said>"  log the rejection in qa/FIXES.md and in docs/LEARNING.md with "became: TODO";
                                                   removes any earlier approval.
  review.py learned <n> "<check or rule that now prevents it>" <path of the file that holds it>      close learning-log entry n
  review.py queue                                  everything waiting for the user, across all videos (one line each)
  review.py sheet                                  one file for one sitting: deliver/REVIEW_SHEET.md with every hook set to pick from,
                                                   every script to approve and every film to approve, in full
Rule: a rejection is not finished until it has become a check in a tool or a rule in a skill. doctor.py fails while an entry says TODO."""
import sys, os, re, json, hashlib, datetime, subprocess
T = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.abspath(os.path.join(T, '..', '..', '..')); LEARN = os.path.join(ROOT, 'docs', 'LEARNING.md')
rd = lambda p: open(p, encoding='utf-8').read() if os.path.isfile(p) else ''
def die(m): print('error: ' + m); sys.exit(1)
cmd = sys.argv[1] if len(sys.argv) > 1 else ''
def decisions(V, sha, q):
    """Every warning needs a written decision: NOTES.md must have '## QA decisions <first 12 of the film sha>' with one '- ' line per warning."""
    n = sum(1 for l, a, m in q.get('results', []) if l == 'WARN')
    m = re.search(r'^## QA decisions ' + sha[:12] + r'[^\n]*\n((?:(?!^## ).*\n?)*)', rd(os.path.join(V, 'NOTES.md')), re.M)
    have = len(re.findall(r'^- \S', m.group(1), re.M)) if m else 0
    return n, have
def state(V):
    film = os.path.join(V, 'out', 'film.mp4')
    if not os.path.isfile(film): die('no out/film.mp4')
    sha = hashlib.sha256(open(film, 'rb').read()).hexdigest()
    try: q = json.load(open(os.path.join(V, 'qa', 'result.json')))
    except Exception: q = {}
    rv = rd(os.path.join(V, 'qa', 'review.md'))
    return film, sha, q, rv
if cmd == 'form':
    V = os.path.abspath(sys.argv[2]); film, sha, q, rv = state(V); rel = os.path.relpath(V, os.path.join(ROOT, 'projects'))
    auto = q.get('pass') and q.get('film_sha256') == sha; rev = rv.startswith('REVIEW: PASS') and sha[:12] in rv
    warns = [f'- [{a}] {m}' for l, a, m in q.get('results', []) if l == 'WARN'] if q.get('film_sha256') == sha else []
    notes = rd(os.path.join(V, 'NOTES.md')); hook = (re.search(r'^CHOSEN:.*$', rd(os.path.join(V, 'source', 'hooks.md')), re.M) or [''])[0]
    cap = rd(os.path.join(V, 'source', 'cap.txt')) or rd(os.path.join(V, 'source', 'vo.txt'))
    scores = '\n'.join(l for l in rv.splitlines() if l.startswith('|'))[:1500]
    not_ready = '' if auto and rev else '\n**Not ready for the user yet: the first two layers have not passed for this exact file.**\n'
    open(os.path.join(V, 'qa', 'REVIEW_FORM.md'), 'w', encoding='utf-8').write(f"""# Review form: {rel}
Film: `{film}`  ·  sha {sha[:12]}  ·  {datetime.date.today()}
Automatic QA: {'PASS' if auto else 'NOT PASSED for this file'}  ·  Independent review: {'PASS' if rev else 'NOT PASSED for this file'}
{not_ready}
## Watch it twice
1. Sound ON, phone in hand, once at normal speed. 2. Sound OFF, once.

## Judge (yes / no; one "no" is enough to send it back)
- [ ] First 3 seconds: would I stop scrolling? The hook: {hook or '(no CHOSEN line)'}
- [ ] Voice: every word pronounced right, pauses where a person would pause
- [ ] Captions: spelling right, on time with the voice
- [ ] Looks like our brand in one second; nothing clipped, crowded or hard to read
- [ ] Every number and claim is right
- [ ] Not boring anywhere (note the second where it sags)
- [ ] I would send this to a colleague

## Reviewer's scores
{scores or '(no review yet)'}

## Open warnings and what was decided
{chr(10).join(warns) or '- none'}

Decisions (NOTES.md must hold `## QA decisions {sha[:12]}` with one `- ` line per warning; approval is refused without it):
{notes[-1200:] or '(NOTES.md is empty)'}

## Caption text as it will be read
{cap or '(none)'}

## Your answer (say it in chat; it is recorded with review.py)
APPROVE, or FIX with a list: `12s: what is wrong`
""")
    print('wrote ' + os.path.join(V, 'qa', 'REVIEW_FORM.md'))
elif cmd == 'approve':
    V = os.path.abspath(sys.argv[2]); words = sys.argv[3] if len(sys.argv) > 3 else ''
    if len(words) < 2: die("give the user's own words of approval for this film")
    film, sha, q, rv = state(V)
    if not (q.get('pass') and q.get('film_sha256') == sha): die('automatic QA has not passed for this exact film file')
    if not (rv.startswith('REVIEW: PASS') and sha[:12] in rv): die('the independent review has not passed for this exact film file')
    n, have = decisions(V, sha, q)
    if have < n: die(f'{n} warnings but only {have} decisions: NOTES.md needs "## QA decisions {sha[:12]}" with one "- " line per warning (fixed, or why it is fine)')
    open(os.path.join(V, 'qa', 'APPROVED'), 'w', encoding='utf-8').write(f'{sha[:12]} approved by the user on {datetime.date.today()}: "{words}"\n')
    print('approval recorded for film ' + sha[:12])
elif cmd == 'reject':
    V = os.path.abspath(sys.argv[2]); words = sys.argv[3] if len(sys.argv) > 3 else ''
    if len(words) < 3: die('write what the user said was wrong')
    film, sha, q, rv = state(V); rel = os.path.relpath(V, os.path.join(ROOT, 'projects')); today = datetime.date.today()
    open(os.path.join(V, 'qa', 'FIXES.md'), 'a', encoding='utf-8').write(f'\n## {today} film {sha[:12]} rejected by the user\n{words}\n')
    ap = os.path.join(V, 'qa', 'APPROVED')
    if os.path.isfile(ap): os.remove(ap)
    n = len(re.findall(r'^\|\s*\d+\s*\|', rd(LEARN), re.M)) + 1
    open(LEARN, 'a', encoding='utf-8').write(f'| {n} | {today} | {rel}: {words.replace("|", "/")[:160]} | TODO | TODO |\n')
    print(f'rejection logged as learning entry {n}. Fix the film, then turn the lesson into a check or rule: review.py learned {n} "..." <file>')
elif cmd == 'learned':
    n, what, path = sys.argv[2], sys.argv[3], sys.argv[4]
    if not os.path.exists(os.path.join(ROOT, path)): die('that file does not exist: give the tool or skill that now holds the check or rule')
    t = rd(LEARN); new, k = re.subn(r'^(\|\s*' + re.escape(n) + r'\s*\|[^|]*\|[^|]*\|)\s*TODO\s*\|\s*TODO\s*\|', lambda m: f'{m.group(1)} {what} | `{path}` |', t, flags=re.M)
    if not k: die('no open entry ' + n)
    open(LEARN, 'w', encoding='utf-8').write(new); print(f'learning entry {n} closed')
elif cmd == 'decisions':        # used by deliver.sh
    V = os.path.abspath(sys.argv[2]); film, sha, q, rv = state(V); n, have = decisions(V, sha, q)
    if have < n: die(f'{n} warnings but only {have} written decisions in NOTES.md (## QA decisions {sha[:12]})')
    print(f'{n} warnings, {have} decisions')
elif cmd == 'sheet':
    import glob
    P = os.path.join(ROOT, 'projects'); hooks, scripts, films = [], [], []
    for src in sorted(glob.glob(os.path.join(P, '*', '*', '[!_]*', 'source'))):
        V = os.path.dirname(src); rel = os.path.relpath(V, P)
        if not os.path.isfile(os.path.join(os.path.dirname(V), 'ip.json')): continue
        hk = rd(os.path.join(src, 'hooks.md')); sc = rd(os.path.join(src, 'script.md'))
        if hk and not re.search(r'^CHOSEN:', hk, re.M):
            tests = sorted(glob.glob(os.path.join(src, 'hooks_test*.txt')), key=os.path.getmtime)
            lines = [l.strip().replace('*', '') for l in rd(tests[-1]).splitlines() if l.strip() and not l.startswith('#')] if tests else []
            judge = sorted(glob.glob(os.path.join(src, 'hooks_judge*.md')), key=os.path.getmtime)
            hooks.append(f"### {rel}\n" + (''.join(f'{i}. {l}\n' for i, l in enumerate(lines, 1)) or '(no measured list yet: the hook gate has not finished)\n') + (f"Judge's notes, on-screen text and script notes: `{judge[-1]}`\nAudio: `{os.path.dirname(tests[-1])}/hook_tests*/`\n" if judge and tests else '') + 'Your pick: ___\n')
        elif sc and 'APPROVED:' not in sc and os.path.isfile(os.path.join(src, 'script.ok')):
            scripts.append(f"### {rel}\n" + '\n'.join(l for l in sc.splitlines() if l.startswith('|') or re.match(r'^(language|target_seconds|topic_type|trigger|retell):', l)) + '\nApprove / change: ___\n')
        film = os.path.join(V, 'out', 'film.mp4')
        if os.path.isfile(film):
            sha = hashlib.sha256(open(film, 'rb').read()).hexdigest(); rv = rd(os.path.join(V, 'qa', 'review.md'))
            try: q = json.load(open(os.path.join(V, 'qa', 'result.json')))
            except Exception: q = {}
            if q.get('pass') and q.get('film_sha256') == sha and rv.startswith('REVIEW: PASS') and sha[:12] in rv and sha[:12] not in rd(os.path.join(V, 'qa', 'APPROVED')):
                subprocess.run([sys.executable, os.path.abspath(__file__), 'form', V], capture_output=True)
                films.append(f"### {rel}\nFilm: `{film}`\nForm: `{os.path.join(V, 'qa', 'REVIEW_FORM.md')}`\nApprove / fix: ___\n")
    out = os.path.join(ROOT, 'deliver', 'REVIEW_SHEET.md'); os.makedirs(os.path.dirname(out), exist_ok=True)
    sec = lambda title, items: f'## {title} ({len(items)})\n\n' + ('\n'.join(items) if items else 'nothing waiting\n') + '\n'
    open(out, 'w', encoding='utf-8').write(f'# Review sheet, {datetime.date.today()}\nEverything that waits for you, in one place. Answer in chat; each answer is recorded with your words.\n\n' + sec('Hooks to pick', hooks) + sec('Scripts to approve', scripts) + sec('Films to approve', films))
    print(f'wrote {out}: {len(hooks)} hook sets, {len(scripts)} scripts, {len(films)} films')
elif cmd == 'queue':
    out = subprocess.run([sys.executable, os.path.join(T, 'status.py')], capture_output=True, text=True).stdout
    w = [l for l in out.splitlines() if 'WAITING FOR THE USER' in l]
    print('\n'.join(w) if w else 'nothing is waiting for the user')
    todo = [l for l in rd(LEARN).splitlines() if '| TODO |' in l]
    if todo: print(f'\n{len(todo)} rejections not yet turned into a check or rule:'); [print('  ' + l) for l in todo]
else: print(__doc__)
