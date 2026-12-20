#!/usr/bin/env python3
"""Runs of the exploratory agent A5 (protocol addendum v1.2, draft). Copy of a4_run.py with A4 -> A5, 20 Dec 2026 (Claude).
Same pilot criteria (addendum section 5), same order and stop rule as A4.

A5 = opencode 2.3.0 with inkling-2-mini (run_one.py agent key 'opencode-a5'). This script does not change main_run.py,
so the order and the runs of A1 and A2 do not change.

--pilot  the 5 pilot tasks (P-*) x 2 conditions x 1 run = 10 runs, random order (seed 42); then the pass criteria of
         addendum section 5 are computed and written to runs/A5_PILOT.json.
--main   144 runs: the v1.0 order (main_run.global_order(), seed 42) restricted to A3 and repeat 1, with agent A3 replaced by A5.
         So A5 gets the same task and condition sequence that A3 had. The stop rule of v1.0 section 3.1 is applied after the
         first 36 A5 runs (runs/A5_STOP_RULE.json).
Resumes: a combination with a finished run.json (no usage-limit hit) is skipped. runs/STOP stops after the current run.
Log: runs/main_run.log (same file as the main runs, lines start with "opencode-a5").
"""
import argparse, json, os, random, statistics, subprocess, sys, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import main_run as M
import pilot_run as PR

AG = 'opencode-a5'


def run(tid, sysm, ref, c, r, timeout, dry):
    cmd = [sys.executable, M.RUN_ONE, '--task-id', tid, '--system', sysm, '--condition', c, '--agent', AG,
           '--rep', str(r), '--reference', ref, '--timeout', str(timeout)]
    if dry:
        print(' '.join(cmd)); return True
    t0, started = time.monotonic(), M.now()
    p = subprocess.run(cmd, capture_output=True, text=True)
    out = p.stdout + p.stderr
    last = (p.stdout.strip().splitlines() or [''])[-1][:300]
    M.write_index([started, -1, tid, sysm, c, AG, r, p.returncode, round(time.monotonic() - t0, 1), False, last])
    M.log(f'{AG} {tid} {c} r{r}: exit {p.returncode} {last}')
    if p.returncode != 0 and 'STOP' in out:
        M.log(f'{AG}: run_one.py stopped the run (checks failed): stop. Tail: {out[-300:]}'); return False
    return True


def pilot(a):
    combos = [(t, c) for t in PR.pilot_tasks() for c in M.CONDITIONS]
    random.Random(42).shuffle(combos)
    for t, c in combos:
        if os.path.exists(os.path.join(M.RUNS, 'STOP')):
            M.log(f'{AG}: runs/STOP found: stop'); return
        if M.finished(t['task_id'], t['system'], c, AG, 1):
            continue
        if not run(t['task_id'], t['system'], t['reference'], c, 1, a.timeout, a.dry_run):
            return
    if a.dry_run:
        return
    recs = [M.finished(t['task_id'], t['system'], c, AG, 1) for t, c in combos]
    recs = [r for r in recs if r]
    mcp = [r for r in recs if r['condition'] == 'mcp']
    secs = [r['agent_seconds'] for r in recs]
    res = {'evaluated_utc': M.now(), 'runs': len(recs),
           'timeouts': sum(r.get('agent_exit') == 'timeout' for r in recs),
           # parsable code, as in postprocess.py: the AST measure has counts and no parse errors
           'parse_fail': sum(not ((r.get('ast') or {}).get('counts') and not (r.get('ast') or {}).get('parse_errors')) for r in recs),
           'mcp_runs': len(mcp), 'mcp_calls': [r.get('mcp_calls') or 0 for r in mcp],
           'median_seconds': statistics.median(secs) if secs else None, 'run_ids': [r['run_id'] for r in recs]}
    res['pass'] = (res['runs'] == len(combos) and res['timeouts'] <= 1 and res['parse_fail'] == 0
                   and all(1 <= k <= 25 for k in res['mcp_calls']) and res['median_seconds'] <= 600)
    json.dump(res, open(os.path.join(M.RUNS, 'A5_PILOT.json'), 'w'), indent=1)
    M.log(f'{AG}: pilot {res["runs"]} runs, {res["timeouts"]} timeouts, {res["parse_fail"]} without parsable code, '
          f'MCP calls {res["mcp_calls"]}, median {res["median_seconds"]} s -> pass={res["pass"]}')


def stop_rule(order):
    runs = []
    for (tid, sysm, _ref, c, _ag, r) in order:
        rec = M.finished(tid, sysm, c, AG, r)
        if rec is None:
            return None
        runs.append(rec)
        if len(runs) == M.A3_FIRST:
            break
    if len(runs) < M.A3_FIRST:
        return None
    timeouts = sum(r.get('agent_exit') == 'timeout' for r in runs)
    mcp = [r for r in runs if r['condition'] == 'mcp']
    many = sum((r.get('mcp_calls') or 0) > M.A3_CALLS for r in mcp)
    res = {'evaluated_utc': M.now(), 'runs': len(runs), 'timeouts': timeouts, 'timeout_share': round(timeouts / len(runs), 3),
           'mcp_runs': len(mcp), 'mcp_runs_over_25_calls': many, 'over_25_share': round(many / len(mcp), 3) if mcp else 0.0,
           'run_ids': [r['run_id'] for r in runs]}
    res['stop'] = res['timeout_share'] > M.A3_SHARE or res['over_25_share'] > M.A3_SHARE
    return res


def main_runs(a):
    if not os.path.exists(os.path.join(M.RUNS, 'A5_PILOT.json')) or not json.load(open(os.path.join(M.RUNS, 'A5_PILOT.json')))['pass']:
        sys.exit('A5 pilot not passed (runs/A5_PILOT.json): no main runs')
    order = [x for x in M.global_order() if x[4] == 'opencode' and x[5] == 1]
    assert len(order) == 144, len(order)
    rule_path = os.path.join(M.RUNS, 'A5_STOP_RULE.json')
    checked = os.path.exists(rule_path)
    if checked and json.load(open(rule_path))['stop']:
        M.log(f'{AG}: A5 stop rule was met earlier: no runs'); return
    M.log(f'start: agents [{AG!r}] (addendum v1.2), timeout {a.timeout} s, {len(order)} runs')
    for (tid, sysm, ref, c, _ag, r) in order:
        if os.path.exists(os.path.join(M.RUNS, 'STOP')):
            M.log(f'{AG}: runs/STOP found: stop'); return
        if M.finished(tid, sysm, c, AG, r):
            continue
        if not run(tid, sysm, ref, c, r, a.timeout, a.dry_run):
            return
        if not checked and not a.dry_run:
            res = stop_rule(order)
            if res is not None:
                checked = True
                json.dump(res, open(rule_path, 'w'), indent=1)
                M.log(f'{AG}: A5 stop rule evaluated: {res["timeouts"]}/{res["runs"]} timeouts, '
                      f'{res["mcp_runs_over_25_calls"]}/{res["mcp_runs"]} MCP runs over 25 calls -> stop={res["stop"]}')
                if res['stop']:
                    M.log(f'{AG}: A5 stops (addendum section 4)'); return
    M.log(f'{AG}: no runs left')


if __name__ == '__main__':
    ap = argparse.ArgumentParser()
    g = ap.add_mutually_exclusive_group(required=True)
    g.add_argument('--pilot', action='store_true'); g.add_argument('--main', action='store_true')
    ap.add_argument('--timeout', type=int, default=900)
    ap.add_argument('--dry-run', action='store_true')
    a = ap.parse_args()
    pilot(a) if a.pilot else main_runs(a)
