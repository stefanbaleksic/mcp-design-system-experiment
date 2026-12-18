#!/usr/bin/env python3
"""Render the built output of each run (dist/) with render/render.mjs, the same settings as the references (protocol 5.2).
Output: runs/<run_id>.render/output.png, .html, .axe.json, .render.json. Skips runs that already have output.render.json.
usage: render_runs.py [--prefix P-]   (pilot runs by default)"""
import argparse, glob, json, os, socket, subprocess, sys, threading, http.server, functools
ROOT = os.path.expanduser('~/design-systems-t2/mcp-experiment'); RUNS = os.path.join(ROOT, 'runs')
def free_port():
    s = socket.socket(); s.bind(('127.0.0.1', 0)); p = s.getsockname()[1]; s.close(); return p
def serve(d):
    h = functools.partial(http.server.SimpleHTTPRequestHandler, directory=d)
    h.log_message = lambda *a: None
    srv = http.server.ThreadingHTTPServer(('127.0.0.1', free_port()), h)
    threading.Thread(target=srv.serve_forever, daemon=True).start(); return srv
ap = argparse.ArgumentParser(); ap.add_argument('--prefix', default='P-'); a = ap.parse_args()
done = 0
for f in sorted(glob.glob(os.path.join(RUNS, a.prefix + '*.run.json'))):
    r = json.load(open(f)); rid = r['run_id']; dist = os.path.join(RUNS, rid, 'dist'); out = os.path.join(RUNS, rid + '.render')
    if not r.get('build_ok') or not os.path.isdir(dist) or os.path.exists(os.path.join(out, 'output.render.json')):
        continue
    os.makedirs(out, exist_ok=True); srv = serve(dist)
    p = subprocess.run(['node', os.path.join(ROOT, 'render', 'render.mjs'), f'http://127.0.0.1:{srv.server_address[1]}/', os.path.join(out, 'output')],
                       cwd=os.path.join(ROOT, 'render'), capture_output=True, text=True, timeout=180)
    srv.shutdown(); done += 1
    res = json.load(open(os.path.join(out, 'output.render.json'))) if os.path.exists(os.path.join(out, 'output.render.json')) else {}
    print(rid, 'ok' if res.get('ok') else 'FAIL', p.returncode, (p.stderr or '')[-200:].strip())
print('rendered', done)
