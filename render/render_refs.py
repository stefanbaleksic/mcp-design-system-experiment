#!/usr/bin/env python3
"""Render the reference story of every task from the locally built Storybook. DRAFT v0.1, 18 Dec 2026.
usage: render_refs.py <system: Carbon|HDS> <storybook-static dir> <port>
Writes reference/<system>/<task_id>.{png,html,axe.json,render.json} and reference/<system>/refs.csv.
task_id = <S|P><system letter><row number>, for example S-C-01 (main sample) and P-C-01 (pilot), in the order of the task files.
"""
import csv, json, os, re, subprocess, sys, time, hashlib, http.server, threading, functools

system, sb, port = sys.argv[1], sys.argv[2], int(sys.argv[3])
ROOT = os.path.expanduser('~/design-systems-t2/mcp-experiment')
OUT = os.path.join(ROOT, 'reference', system.lower())
os.makedirs(OUT, exist_ok=True)
idx = json.load(open(os.path.join(sb, 'index.json')))['entries']
norm = lambda s: re.sub(r'[^a-z0-9]', '', s.lower())

handler = functools.partial(http.server.SimpleHTTPRequestHandler, directory=sb)
class Quiet(handler.func):
    def log_message(self, *a): pass
srv = http.server.ThreadingHTTPServer(('127.0.0.1', port), functools.partial(Quiet, directory=sb))
threading.Thread(target=srv.serve_forever, daemon=True).start()

rows = []
for kind, f in (('S', 'task_sample_v3.csv'), ('P', 'pilot_tasks_v3.csv')):
    n = 0
    for r in csv.DictReader(open(os.path.join(ROOT, 'tasks', f))):
        if r['system'] != system: continue
        n += 1
        tid = f'{kind}-{system[0]}-{n:02d}'
        c = [e for e in idx.values() if e.get('type') == 'story' and e['importPath'].endswith('/' + r['file'])
             and norm(e['id'].split('--')[1]) == norm(r['story'])]
        rec = dict(task_id=tid, **r, story_id=c[0]['id'] if len(c) == 1 else '', matches=len(c))
        if len(c) == 1:
            url = f'http://127.0.0.1:{port}/iframe.html?id={c[0]["id"]}&viewMode=story'
            p = subprocess.run(['node', os.path.join(ROOT, 'render', 'render.mjs'), url, os.path.join(OUT, tid)],
                               capture_output=True, text=True, cwd=os.path.join(ROOT, 'render'))
            try:
                res = json.loads(p.stdout.strip().splitlines()[-1])
            except Exception:
                res = {'ok': False, 'error': (p.stderr or p.stdout)[-300:]}
            rec.update(render_ok=res.get('ok'), empty=res.get('empty'), console_errors=len(res.get('console_errors', [])),
                       axe=json.dumps(res.get('axe_by_impact', {})), error=res.get('error', ''), opened_overlay=res.get('opened_overlay'))
            png = os.path.join(OUT, tid + '.png')
            rec['png_sha256'] = hashlib.sha256(open(png, 'rb').read()).hexdigest() if os.path.exists(png) else ''
        rows.append(rec)
        print(tid, rec['story_id'], rec.get('render_ok'), rec.get('empty'), rec.get('error', '')[:80], flush=True)
keys = sorted({k for r in rows for k in r}, key=lambda k: list(rows[0]).index(k) if k in rows[0] else 99)
w = csv.DictWriter(open(os.path.join(OUT, 'refs.csv'), 'w', newline=''), fieldnames=keys); w.writeheader(); w.writerows(rows)
srv.shutdown()
