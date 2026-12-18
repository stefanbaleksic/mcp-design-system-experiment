#!/usr/bin/env python3
"""Pilot runner for the MCP experiment (INFOTEH 2027, paper 2). DRAFT 0.1, 18 Dec 2026.

Runs run_one.py for every pilot task (P-*) x condition x agent x repeat, in a random order (seed 42), one run at a time.
Resumes: a combination that already has a finished run.json in runs/ (without a usage-limit hit) is skipped.
Pilot outputs are not analysed for H1 (protocol 3); they set the time limit, the A3 decision, the capacity of Codex
and the power simulation.

usage: pilot_run.py [--agents claude,codex,opencode] [--conditions none,mcp] [--reps 1] [--timeout 900] [--dry-run]
Output: runs/pilot_index.csv (one line per started run) and the files of run_one.py.
"""
import argparse, csv, glob, json, os, random, subprocess, sys, time
from datetime import datetime, timezone

ROOT = os.path.expanduser('~/design-systems-t2/mcp-experiment')
RUN_ONE = os.path.join(ROOT, 'ds-mcp', 'run_one.py')


def pilot_tasks():
    out = []
    for system in ('carbon', 'hds'):
        with open(os.path.join(ROOT, 'reference', system, 'refs.csv')) as f:
            for r in csv.DictReader(f):
                if r['task_id'].startswith('P-') and r['render_ok'] == 'True':
                    out.append({'task_id': r['task_id'], 'system': system,
                                'reference': os.path.join(ROOT, 'reference', system, r['task_id'] + '.png')})
    return out


def done(task_id, system, condition, agent, rep):
    pat = os.path.join(ROOT, 'runs', f'{task_id}__{system}__{condition}__{agent}__r{rep}__*.run.json')
    for p in glob.glob(pat):
        try:
            r = json.load(open(p))
        except ValueError:
            continue
        if not r.get('usage_limit_hit'):
            return True
    return False


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--agents', default='claude,codex,opencode')
    ap.add_argument('--conditions', default='none,mcp')
    ap.add_argument('--reps', type=int, default=1)
    ap.add_argument('--timeout', type=int, default=900)
    ap.add_argument('--dry-run', action='store_true')
    a = ap.parse_args()
    tasks = pilot_tasks()
    combos = [(t, c, ag, r) for t in tasks for c in a.conditions.split(',') for ag in a.agents.split(',')
              for r in range(1, a.reps + 1)]
    random.Random(42).shuffle(combos)
    print(f'{len(tasks)} pilot tasks, {len(combos)} runs planned', flush=True)
    idx = os.path.join(ROOT, 'runs', 'pilot_index.csv')
    new = not os.path.exists(idx)
    with open(idx, 'a', newline='') as f:
        w = csv.writer(f)
        if new and not a.dry_run:
            w.writerow(['started_utc', 'task_id', 'system', 'condition', 'agent', 'rep', 'exit', 'seconds', 'last_line'])
        for t, c, ag, r in combos:
            if done(t['task_id'], t['system'], c, ag, r):
                continue
            cmd = [sys.executable, RUN_ONE, '--task-id', t['task_id'], '--system', t['system'], '--condition', c,
                   '--agent', ag, '--rep', str(r), '--reference', t['reference'], '--timeout', str(a.timeout)]
            if a.dry_run:
                print(' '.join(cmd))
                continue
            t0 = time.monotonic()
            started = datetime.now(timezone.utc).isoformat()
            p = subprocess.run(cmd, capture_output=True, text=True)
            last = (p.stdout.strip().splitlines() or [''])[-1][:300]
            w.writerow([started, t['task_id'], t['system'], c, ag, r, p.returncode, round(time.monotonic() - t0, 1), last])
            f.flush()
            print(t['task_id'], c, ag, r, p.returncode, last, flush=True)
            if 'usage limit' in (p.stdout + p.stderr).lower():
                print('usage limit reached: stop, and resume later', flush=True)
                break


if __name__ == '__main__':
    main()
