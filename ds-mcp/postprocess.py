#!/usr/bin/env python3
"""After the runs: render, similarity and one table of all runs (MCP experiment, INFOTEH 2027). DRAFT 0.1, 18 Dec 2026 (Claude).

Steps (each step skips the runs that it already did, so it can run during the main runs and again at the end):
 1. render: render_runs.py --prefix <prefix> (Playwright, same settings as the references; axe-core)       -> runs/<id>.render/
 2. similarity: sim/similarity.py (LPIPS, DINOv2, SSIM) of each rendered output against its reference       -> runs/<id>.render/output.sim.json
 3. table: one row per run.json (usage-limit hits are rows too, with usage_limit_hit = True)                -> results/<name>.csv
Primary outcome (protocol 5.1): ds / (ds + ds_invalid + native_ui + local + other_lib + unknown); native_box and icons out.

usage: postprocess.py [--prefix S-] [--name main_runs] [--skip-render] [--skip-sim]
"""
import argparse, csv, glob, hashlib, json, os, subprocess, sys

ROOT = os.path.expanduser('~/design-systems-t2/mcp-experiment')
RUNS = os.path.join(ROOT, 'runs')
PY_SIM = os.path.join(ROOT, 'sim', '.venv', 'bin', 'python')
SIM = os.path.join(ROOT, 'sim', 'similarity.py')
DENOM = ('ds', 'ds_invalid', 'native_ui', 'local', 'other_lib', 'unknown')
COLS = ['run_id', 'task_id', 'system', 'stratum', 'condition', 'agent', 'rep', 'started', 'usage_limit_hit', 'agent_exit',
        'timeout', 'agent_seconds', 'model_reported', 'tool_version', 'build_ok', 'parse_ok', 'ds', 'ds_invalid', 'ds_icon',
        'native_ui', 'native_box', 'local', 'other_lib', 'unknown', 'denom', 'ds_share_primary', 'ds_components_distinct',
        'mcp_calls', 'uses_reference_png', 'scaffold_changed', 'render_ok', 'render_empty', 'axe_critical', 'axe_serious',
        'axe_moderate', 'axe_minor', 'axe_rules', 'empty_output', 'lpips_alex', 'dinov2_cosine', 'ssim', 'tok_new_input', 'tok_cached_input', 'tok_output', 'tok_reasoning',
        'turns', 'plan_type']


def sha256(p):
    return hashlib.sha256(open(p, 'rb').read()).hexdigest()


def strata():
    out = {}
    for system in ('carbon', 'hds'):
        for r in csv.DictReader(open(os.path.join(ROOT, 'reference', system, 'refs.csv'))):
            out[r['task_id']] = r['stratum']
    return out


def similarity(prefix):
    n = 0
    for f in sorted(glob.glob(os.path.join(RUNS, prefix + '*.render', 'output.png'))):
        d = os.path.dirname(f); out = os.path.join(d, 'output.sim.json')
        if os.path.exists(out):
            continue
        rid = os.path.basename(d)[:-len('.render')]; tid, system = rid.split('__')[:2]
        ref = os.path.join(ROOT, 'reference', system, tid + '.png')
        p = subprocess.run([PY_SIM, SIM, ref, f, '--json', out], capture_output=True, text=True, timeout=600)
        n += 1
        if p.returncode != 0:
            print(rid, 'similarity FAIL', p.stderr[-300:].strip())
    print('similarity computed for', n, 'runs')


def row(rec, strat):
    rid = rec['run_id']; ast = rec.get('ast') or {}; c = ast.get('counts') or {}
    rd = os.path.join(RUNS, rid + '.render')
    rj = json.load(open(os.path.join(rd, 'output.render.json'))) if os.path.exists(os.path.join(rd, 'output.render.json')) else {}
    sj = json.load(open(os.path.join(rd, 'output.sim.json'))) if os.path.exists(os.path.join(rd, 'output.sim.json')) else {}
    axe = rj.get('axe_by_impact') or {}
    denom = sum(c.get(k, 0) for k in DENOM) if c else None
    return {
        'run_id': rid, 'task_id': rec['task_id'], 'system': rec['system'], 'stratum': strat.get(rec['task_id'], ''),
        'condition': rec['condition'], 'agent': rec['agent'], 'rep': rec['rep'], 'started': rec.get('started'),
        'usage_limit_hit': bool(rec.get('usage_limit_hit')), 'agent_exit': rec.get('agent_exit'),
        'timeout': rec.get('agent_exit') == 'timeout', 'agent_seconds': rec.get('agent_seconds'),
        'model_reported': ';'.join(rec.get('model_reported') or []), 'tool_version': rec.get('tool_version'),
        'build_ok': rec.get('build_ok'), 'parse_ok': bool(c) and not ast.get('parse_errors'),
        **{k: c.get(k) for k in ('ds', 'ds_invalid', 'ds_icon', 'native_ui', 'native_box', 'local', 'other_lib', 'unknown')},
        'denom': denom, 'ds_share_primary': (c.get('ds', 0) / denom) if denom else None,
        'ds_components_distinct': ast.get('ds_components_distinct'), 'mcp_calls': rec.get('mcp_calls'),
        'uses_reference_png': rec.get('uses_reference_png'), 'scaffold_changed': ';'.join(rec.get('scaffold_changed') or []),
        'render_ok': rj.get('ok'), 'render_empty': rj.get('empty'),
        'axe_critical': axe.get('critical', 0) if rj else None, 'axe_serious': axe.get('serious', 0) if rj else None,
        'axe_moderate': axe.get('moderate', 0) if rj else None, 'axe_minor': axe.get('minor', 0) if rj else None,
        'axe_rules': rj.get('axe_rules'), 'empty_output': sj.get('empty_output'), 'lpips_alex': sj.get('lpips_alex'),
        'dinov2_cosine': sj.get('dinov2_cosine'), 'ssim': sj.get('ssim'),
        **{'tok_' + k: (rec.get('tokens') or {}).get(k) for k in ('new_input', 'cached_input', 'output', 'reasoning')},
        'turns': (rec.get('tokens') or {}).get('turns'),
        'plan_type': (rec.get('codex_rate_limits') or {}).get('plan_type', ''),
    }


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--prefix', default='S-'); ap.add_argument('--name', default='main_runs')
    ap.add_argument('--skip-render', action='store_true'); ap.add_argument('--skip-sim', action='store_true')
    a = ap.parse_args()
    if not a.skip_render:
        subprocess.run([sys.executable, os.path.join(ROOT, 'ds-mcp', 'render_runs.py'), '--prefix', a.prefix], check=False)
    if not a.skip_sim:
        similarity(a.prefix)
    strat = strata()
    rows = [row(json.load(open(f)), strat) for f in sorted(glob.glob(os.path.join(RUNS, a.prefix + '*.run.json')))]
    os.makedirs(os.path.join(ROOT, 'results'), exist_ok=True)
    out = os.path.join(ROOT, 'results', a.name + '.csv')
    with open(out, 'w', newline='') as f:
        w = csv.DictWriter(f, fieldnames=COLS); w.writeheader(); w.writerows(rows)
    # element level (protocol 5.3): one row per JSX element of each run, with the run's design factors
    eout = os.path.join(ROOT, 'results', a.name + '_elements.csv')
    with open(eout, 'w', newline='') as f:
        w = csv.writer(f); w.writerow(['run_id', 'task_id', 'system', 'stratum', 'condition', 'agent', 'rep', 'file', 'line', 'element', 'class', 'origin'])
        for r in rows:
            p = os.path.join(RUNS, r['run_id'] + '.elements.csv')
            if r['usage_limit_hit'] or not os.path.exists(p):
                continue
            for e in csv.DictReader(open(p)):
                w.writerow([r['run_id'], r['task_id'], r['system'], r['stratum'], r['condition'], r['agent'], r['rep'],
                            e['file'], e['line'], e['element'], e['class'], e['origin']])
    print(f'{eout}: SHA-256 {sha256(eout)[:16]}')
    ok = [r for r in rows if not r['usage_limit_hit']]
    print(f'{out}: {len(rows)} rows ({len(rows) - len(ok)} usage-limit hits), SHA-256 {sha256(out)[:16]}')


if __name__ == '__main__':
    main()
