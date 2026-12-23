#!/usr/bin/env python3
"""Check of the element classes (protocol v1.0 section 5.1, addendum v1.1 section 8.4). 23 Dec 2026 (Claude).

Sample: main runs (task id S-) of the v1.0 agents (claude, codex, opencode), no usage-limit record, no parse error,
denominator above 0; 30 runs drawn with random.Random(42). See DEVIATIONS.md, 23 Dec 2026 12:10 CET.

Output in ~/design-systems-t2/mcp-experiment/validation/:
  ast_check_app.html            offline app for each rater (code with line numbers, one of 8 classes per element, CSV export)
  ast_check_sheet.csv           the same elements as a plain sheet (case, file, line, element, manual_class, note)
  ast_check_key_DO_NOT_OPEN.csv run id, system, condition, agent and the class of the script
The app and the sheet show no run id, condition, agent or script class.

usage: make_ast_check.py [--n 30]
"""
import argparse, csv, glob, json, os, random

ROOT = os.path.expanduser('~/design-systems-t2/mcp-experiment')
RUNS = os.path.join(ROOT, 'runs')
OUT = os.path.join(ROOT, 'validation')
DATA = os.path.join(ROOT, 'ds-mcp', 'ds-mcp-server', 'data')
DENOM = ('ds', 'ds_invalid', 'native_ui', 'local', 'other_lib', 'unknown')
V10_AGENTS = ('claude', 'codex', 'opencode')


def eligible():
    out = []
    for f in sorted(glob.glob(os.path.join(RUNS, 'S-*.run.json'))):
        r = json.load(open(f))
        a = r.get('ast')
        if r.get('agent') not in V10_AGENTS or r.get('usage_limit_hit') or not isinstance(a, dict) or 'counts' not in a:
            continue
        if a.get('parse_errors') or sum(a['counts'].get(k, 0) for k in DENOM) == 0:
            continue
        out.append(r)
    return out


def main(n):
    rs = eligible()
    pick = random.Random(42).sample(rs, min(n, len(rs)))
    os.makedirs(OUT, exist_ok=True)
    cases, sheet, key = [], [], []
    for i, r in enumerate(pick, 1):
        rows = list(csv.DictReader(open(os.path.join(RUNS, r['run_id'] + '.elements.csv'))))
        files = {}
        for name in sorted({row['file'] for row in rows}):
            with open(os.path.join(RUNS, r['run_id'], 'src', name), encoding='utf-8') as fh:
                files[name] = fh.read()
        els = []
        for j, row in enumerate(rows, 1):
            els.append({'id': j, 'file': row['file'], 'line': int(row['line']), 'element': row['element']})
            sheet.append({'case': i, 'element_no': j, 'file': row['file'], 'line': row['line'], 'element': row['element'],
                          'manual_class': '', 'note': ''})
            key.append({'case': i, 'element_no': j, 'run_id': r['run_id'], 'system': r['system'], 'condition': r['condition'],
                        'agent': r['agent'], 'file': row['file'], 'line': row['line'], 'element': row['element'],
                        'ast_class': row['class']})
        cases.append({'case': i, 'system': r['system'], 'files': files, 'elements': els})
    exports = {s: sorted(c['name'] for c in json.load(open(os.path.join(DATA, f'{s}.json')))['components']) for s in ('carbon', 'hds')}
    for name, rows in (('ast_check_sheet.csv', sheet), ('ast_check_key_DO_NOT_OPEN.csv', key)):
        with open(os.path.join(OUT, name), 'w', newline='') as fh:
            w = csv.DictWriter(fh, fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)
    tpl = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'ast_check_app.template.html'), encoding='utf-8').read()
    data = json.dumps({'cases': cases, 'exports': exports}, ensure_ascii=False).replace('</', '<\\/')
    with open(os.path.join(OUT, 'ast_check_app.html'), 'w', encoding='utf-8') as fh:
        fh.write(tpl.replace('/*__DATA__*/null', data))
    print(f'eligible runs: {len(rs)}; picked: {len(pick)}; elements: {len(sheet)}')
    by = {}
    for r in pick:
        by[(r['agent'], r['system'], r['condition'])] = by.get((r['agent'], r['system'], r['condition']), 0) + 1
    print('picked by agent, system, condition:', dict(sorted(by.items())))


if __name__ == '__main__':
    ap = argparse.ArgumentParser(); ap.add_argument('--n', type=int, default=30)
    main(ap.parse_args().n)
