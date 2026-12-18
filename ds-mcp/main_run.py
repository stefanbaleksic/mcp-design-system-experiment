#!/usr/bin/env python3
"""Main runs of the MCP experiment (INFOTEH 2027, paper 2). DRAFT 0.1, 18 Dec 2026 (Claude).

Design (protocol 3): 72 tasks (S-*, 36 per system) x 2 conditions (none, mcp) x 3 agents x 3 repeats = 1,296 runs.
Order: one global random order (random.Random(42).shuffle of the sorted list). Each agent has its own worker and takes
its runs in the order of the global list, so the three agents run in parallel and each one in the frozen order.
One run at a time for each agent (the open model uses the GPU; the two subscription agents have rate limits).

Resume: a combination with a finished run.json (no usage-limit hit) is skipped, so the script can stop and start at any time.
Usage limit: the run is recorded, the worker waits (--limit-wait, default 30 min) and tries the same combination again.
          A run with a usage-limit hit is not a result; it is counted in the index and in the paper (protocol 6.2).
A3 stop rule (protocol 3.1): after the first 36 finished A3 runs, stop A3 if more than 20% reached the time limit,
          or if more than 20% of its MCP runs made more than 25 MCP calls. The decision goes to runs/A3_STOP_RULE.json.
Harness stop: run_one.py exits with "STOP" (model digest or GPU memory limit differs): the worker stops, nothing is retried.
Graceful stop: create the file runs/STOP; each worker stops after its current run.

usage: main_run.py [--agents claude,codex,opencode] [--plan] [--dry-run] [--timeout 900] [--limit-wait 1800]
Output: runs/main_index.csv (one line per started run), runs/main_run.log, and the files of run_one.py.
Start for the night: ds-mcp/main_start.sh (caffeinate, nohup).
"""
import argparse, csv, glob, json, os, random, subprocess, sys, threading, time
from datetime import datetime, timezone

ROOT = os.path.expanduser('~/design-systems-t2/mcp-experiment')
RUNS = os.path.join(ROOT, 'runs')
RUN_ONE = os.path.join(ROOT, 'ds-mcp', 'run_one.py')
AGENTS = ('claude', 'codex', 'opencode')
CONDITIONS = ('none', 'mcp')
REPS = (1, 2, 3)
LOCK = threading.Lock()
A3_FIRST, A3_SHARE, A3_CALLS = 36, 0.20, 25


def now():
    return datetime.now(timezone.utc).isoformat(timespec='seconds')


def log(msg):
    line = f'{now()} {msg}'
    with LOCK:
        print(line, flush=True)
        with open(os.path.join(RUNS, 'main_run.log'), 'a') as f:
            f.write(line + '\n')


def main_tasks():
    out = []
    for system in ('carbon', 'hds'):
        with open(os.path.join(ROOT, 'reference', system, 'refs.csv')) as f:
            for r in csv.DictReader(f):
                if r['task_id'].startswith('S-'):
                    if r['render_ok'] != 'True':
                        sys.exit(f'reference of {r["task_id"]} did not render: stop (protocol 2.4)')
                    out.append({'task_id': r['task_id'], 'system': system,
                                'reference': os.path.join(ROOT, 'reference', system, r['task_id'] + '.png')})
    n = {s: sum(t['system'] == s for t in out) for s in ('carbon', 'hds')}
    if n != {'carbon': 36, 'hds': 36}:
        sys.exit(f'expected 36 main tasks for each system, found {n}: stop')
    return sorted(out, key=lambda t: (t['system'], t['task_id']))


def global_order():
    combos = [(t['task_id'], t['system'], t['reference'], c, ag, r)
              for t in main_tasks() for c in CONDITIONS for ag in AGENTS for r in REPS]
    random.Random(42).shuffle(combos)
    return combos


def finished(task_id, system, condition, agent, rep):
    """The run.json of a finished run (no usage-limit hit), or None."""
    for p in sorted(glob.glob(os.path.join(RUNS, f'{task_id}__{system}__{condition}__{agent}__r{rep}__*.run.json'))):
        try:
            r = json.load(open(p))
        except ValueError:
            continue
        if not r.get('usage_limit_hit'):
            return r
    return None


def write_index(row):
    p = os.path.join(RUNS, 'main_index.csv')
    with LOCK:
        new = not os.path.exists(p)
        with open(p, 'a', newline='') as f:
            w = csv.writer(f)
            if new:
                w.writerow(['started_utc', 'order', 'task_id', 'system', 'condition', 'agent', 'rep', 'exit', 'seconds',
                            'usage_limit', 'last_line'])
            w.writerow(row)


def a3_rule(order):
    """Apply the A3 stop rule to the first 36 finished A3 runs in the global order. None until 36 are finished."""
    runs = []
    for (tid, sysm, _ref, c, ag, r) in order:
        if ag != 'opencode':
            continue
        rec = finished(tid, sysm, c, ag, r)
        if rec is None:
            return None   # the first 36 are counted in the frozen order; wait until they exist
        runs.append(rec)
        if len(runs) == A3_FIRST:
            break
    if len(runs) < A3_FIRST:
        return None
    timeouts = sum(r.get('agent_exit') == 'timeout' for r in runs)
    mcp = [r for r in runs if r['condition'] == 'mcp']
    many = sum((r.get('mcp_calls') or 0) > A3_CALLS for r in mcp)
    res = {'evaluated_utc': now(), 'runs': len(runs), 'timeouts': timeouts, 'timeout_share': round(timeouts / len(runs), 3),
           'mcp_runs': len(mcp), 'mcp_runs_over_25_calls': many, 'over_25_share': round(many / len(mcp), 3) if mcp else 0.0,
           'run_ids': [r['run_id'] for r in runs]}
    res['stop'] = res['timeout_share'] > A3_SHARE or res['over_25_share'] > A3_SHARE
    return res


def worker(agent, order, a):
    mine = [(i, x) for i, x in enumerate(order) if x[4] == agent]
    a3_checked = os.path.exists(os.path.join(RUNS, 'A3_STOP_RULE.json'))
    if a3_checked and agent == 'opencode' and json.load(open(os.path.join(RUNS, 'A3_STOP_RULE.json')))['stop']:
        log('opencode: A3 stop rule was met earlier: worker does not start'); return
    for i, (tid, sysm, ref, c, ag, r) in mine:
        if os.path.exists(os.path.join(RUNS, 'STOP')):
            log(f'{agent}: runs/STOP found: worker stops'); return
        if finished(tid, sysm, c, ag, r):
            continue
        while True:
            cmd = [sys.executable, RUN_ONE, '--task-id', tid, '--system', sysm, '--condition', c, '--agent', ag,
                   '--rep', str(r), '--reference', ref, '--timeout', str(a.timeout)]
            if a.dry_run:
                print(' '.join(cmd)); break
            t0, started = time.monotonic(), now()
            p = subprocess.run(cmd, capture_output=True, text=True)
            out = (p.stdout + p.stderr)
            last = (p.stdout.strip().splitlines() or [''])[-1][:300]
            limit = '"usage_limit": true' in p.stdout or 'usage limit' in out.lower()
            write_index([started, i, tid, sysm, c, ag, r, p.returncode, round(time.monotonic() - t0, 1), limit, last])
            log(f'{agent} #{i} {tid} {c} r{r}: exit {p.returncode} {last}')
            if p.returncode != 0 and 'STOP' in out:
                log(f'{agent}: run_one.py stopped the run (checks failed): worker stops. Tail: {out[-300:]}'); return
            if limit:
                log(f'{agent}: usage limit: wait {a.limit_wait} s and try the same run again')
                time.sleep(a.limit_wait); continue
            break
        if agent == 'opencode' and not a3_checked and not a.dry_run:
            res = a3_rule(order)
            if res is not None:
                a3_checked = True
                json.dump(res, open(os.path.join(RUNS, 'A3_STOP_RULE.json'), 'w'), indent=1)
                log(f'opencode: A3 stop rule evaluated: {res["timeouts"]}/{res["runs"]} timeouts, '
                    f'{res["mcp_runs_over_25_calls"]}/{res["mcp_runs"]} MCP runs over 25 calls -> stop={res["stop"]}')
                if res['stop']:
                    log('opencode: A3 stops (protocol 3.1); the paper reports this'); return
    log(f'{agent}: no runs left')


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--agents', default=','.join(AGENTS))
    ap.add_argument('--timeout', type=int, default=900)
    ap.add_argument('--limit-wait', type=int, default=1800)
    ap.add_argument('--plan', action='store_true', help='print the counts and the first runs of each agent, run nothing')
    ap.add_argument('--dry-run', action='store_true')
    a = ap.parse_args()
    order = global_order()
    agents = [x for x in a.agents.split(',') if x]
    if a.plan:
        print(f'{len(order)} runs in the design')
        for ag in AGENTS:
            mine = [x for x in order if x[4] == ag]
            left = [x for x in mine if not finished(x[0], x[1], x[3], x[4], x[5])]
            print(f'{ag}: {len(mine)} runs, {len(mine) - len(left)} finished, {len(left)} left; next: '
                  + ', '.join(f'{x[0]}/{x[3]}/r{x[5]}' for x in left[:3]))
        return
    log(f'start: agents {agents}, timeout {a.timeout} s, {len(order)} runs in the design')
    ts = [threading.Thread(target=worker, args=(ag, order, a), name=ag) for ag in agents]
    for t in ts:
        t.start()
    for t in ts:
        t.join()
    log('all workers ended')


if __name__ == '__main__':
    main()
