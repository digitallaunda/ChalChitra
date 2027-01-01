#!/usr/bin/env python3
"""Build queue: films are built one after another (never two at once), each followed by the automatic quality gate.   (skill production)
  buildq.py add <video_dir> [...]     add videos whose film.html and voice files are ready
  buildq.py list                      the queue with each job's state
  buildq.py run [--max N]             build the waiting jobs in order; a failed job is marked and the next one starts
  buildq.py clear-done                drop finished jobs from the list
Each job: build.sh film <its own duration> ip '<its own voice timings>' (both read from the film), then qa.py. Logs: <video>/out/queue.log.
A crash or a stop loses nothing: `run` again and the interrupted film resumes from its finished segments. Render speed is about 12 s per
film-second, so a 45 s reel takes about 9 minutes; ten reels fit in a night with room to spare.
The queue never approves, delivers or publishes anything; after a run, the independent review and the user come next (status.py)."""
import sys, os, json, subprocess, datetime
T = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.abspath(os.path.join(T, '..', '..', '..')); Q = os.path.join(ROOT, 'deliver', 'build_queue.json')
load = lambda: json.load(open(Q)) if os.path.isfile(Q) else []
def save(j): os.makedirs(os.path.dirname(Q), exist_ok=True); json.dump(j, open(Q, 'w'), indent=1)
cmd = sys.argv[1] if len(sys.argv) > 1 else ''
if cmd == 'add':
    j = load()
    for v in sys.argv[2:]:
        V = os.path.abspath(v); rel = os.path.relpath(V, ROOT)
        if not os.path.isfile(os.path.join(V, 'film.html')): print(f'skipped {rel}: no film.html'); continue
        if not os.path.isfile(os.path.join(os.path.dirname(V), 'ip.json')): print(f'skipped {rel}: not inside an IP'); continue
        if subprocess.run([sys.executable, os.path.join(T, 'script.py'), 'status', V], capture_output=True).returncode: print(f'skipped {rel}: its script is not checked and approved'); continue
        if any(x['video'] == rel and x['state'] in ('waiting', 'building') for x in j): print(f'already queued: {rel}'); continue
        j.append({'video': rel, 'state': 'waiting', 'added': str(datetime.datetime.now())[:16]}); print('queued ' + rel)
    save(j)
elif cmd == 'list':
    j = load()
    for x in j: print(f"{x['state']:9} {x['video']}  {x.get('note', '')}")
    print(f"{sum(x['state'] == 'waiting' for x in j)} waiting of {len(j)}")
elif cmd == 'clear-done':
    j = [x for x in load() if x['state'] in ('waiting', 'building')]; save(j); print(f'{len(j)} jobs left')
elif cmd == 'run':
    mx = int(sys.argv[sys.argv.index('--max') + 1]) if '--max' in sys.argv else 999; done = 0
    while done < mx:
        j = load(); job = next((x for x in j if x['state'] in ('building', 'waiting')), None)     # an interrupted build comes first and resumes
        if not job: break
        V = os.path.join(ROOT, job['video']); job['state'] = 'building'; save(j)
        os.makedirs(os.path.join(V, 'out'), exist_ok=True); log = open(os.path.join(V, 'out', 'queue.log'), 'a')
        m = subprocess.run(['node', os.path.join(T, 'film_meta.mjs')], cwd=V, capture_output=True, text=True)
        try: meta = json.loads(m.stdout.strip().splitlines()[-1]); assert meta['dur']
        except Exception: job.update(state='failed', note='could not read DUR / __vo from film.html'); save(j); done += 1; continue
        print(f"building {job['video']} ({meta['dur']} s, about {meta['dur'] * 12 / 60:.0f} min)", flush=True)
        b = subprocess.run([os.path.join(T, 'build.sh'), 'film', str(meta['dur']), 'ip', json.dumps(meta['vo'])], cwd=V, stdout=log, stderr=subprocess.STDOUT)
        if b.returncode: job.update(state='failed', note='build failed: see out/queue.log (run again to resume)')
        else:
            q = subprocess.run([sys.executable, os.path.join(T, 'qa.py'), V], stdout=log, stderr=subprocess.STDOUT)
            job.update(state='built', note='AUTO PASS: next is the qa-reviewer' if q.returncode == 0 else 'AUTO FAIL: see qa/report.md')
        job['finished'] = str(datetime.datetime.now())[:16]; save(j); print(f"  {job['state']}: {job['note']}", flush=True); done += 1
    print('queue empty' if not any(x['state'] == 'waiting' for x in load()) else 'stopped at --max')
else: print(__doc__)
