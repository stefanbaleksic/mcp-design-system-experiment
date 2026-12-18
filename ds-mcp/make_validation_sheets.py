#!/usr/bin/env python3
"""Validation sheets for the MCP experiment (protocol draft 5.1 and 5.2). DRAFT 0.1, 18 December 2026.

1) AST check: 30 random runs (seed 42) from runs/*.run.json with parsable code; one row per JSX element from
   <run>.elements.csv, with the class from measure_ast.js hidden. The checker reads the code and writes the class.
2) Visual raters: N random pairs (reference, output render), seed 42, order of runs shuffled; each rater sees the pair
   without condition, agent or system label and rates similarity 1 (very different) to 7 (nearly identical).

usage: make_validation_sheets.py ast   [--n 30]
       make_validation_sheets.py raters [--n 30] (needs renders: runs/<run_id>.render/output.png and reference/<system>/<task>.png)
"""
import argparse, csv, glob, json, os, random, shutil

ROOT = os.path.expanduser('~/design-systems-t2/mcp-experiment')
RUNS = os.path.join(ROOT, 'runs')
OUT = os.path.join(ROOT, 'validation')

def runs():
    out = []
    for f in sorted(glob.glob(os.path.join(RUNS, '*.run.json'))):
        r = json.load(open(f))
        if r.get('task_id', '').startswith(('S-', 'P-')) and isinstance(r.get('ast'), dict) and 'counts' in r['ast']:
            out.append(r)
    return out

def ast_sheet(n):
    rs = [r for r in runs() if r['ast'].get('elements_total', 0) > 0]
    pick = random.Random(42).sample(rs, min(n, len(rs)))
    os.makedirs(OUT, exist_ok=True)
    key, sheet = [], []
    for i, r in enumerate(pick, 1):
        for row in csv.DictReader(open(os.path.join(RUNS, r['run_id'] + '.elements.csv'))):
            sheet.append({'case': i, 'run_folder': r['run_id'], 'file': row['file'], 'line': row['line'], 'element': row['element'],
                          'manual_class': '', 'note': ''})
            key.append({'case': i, 'run_id': r['run_id'], 'file': row['file'], 'line': row['line'], 'element': row['element'],
                        'ast_class': row['class']})
    for name, rows in (('ast_check_sheet.csv', sheet), ('ast_check_key_DO_NOT_OPEN.csv', key)):
        with open(os.path.join(OUT, name), 'w', newline='') as fh:
            w = csv.DictWriter(fh, fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)
    print('AST sheet:', len(pick), 'runs,', len(sheet), 'elements')

def rater_sheet(n):
    rs = [r for r in runs() if os.path.exists(os.path.join(RUNS, r['run_id'] + '.render', 'output.png'))]
    pick = random.Random(42).sample(rs, min(n, len(rs)))
    d = os.path.join(OUT, 'rater_pairs'); os.makedirs(d, exist_ok=True)
    key, sheet = [], []
    for i, r in enumerate(pick, 1):
        ref = os.path.join(ROOT, 'reference', r['system'], r['task_id'] + '.png')
        shutil.copyfile(ref, os.path.join(d, f'pair{i:02d}_A_reference.png'))
        shutil.copyfile(os.path.join(RUNS, r['run_id'] + '.render', 'output.png'), os.path.join(d, f'pair{i:02d}_B_output.png'))
        sheet.append({'pair': i, 'rating_1_to_7': '', 'note': ''})
        key.append({'pair': i, 'run_id': r['run_id'], 'system': r['system'], 'condition': r['condition'], 'agent': r['agent']})
    for name, rows in (('rater_sheet.csv', sheet), ('rater_key_DO_NOT_OPEN.csv', key)):
        with open(os.path.join(OUT, name), 'w', newline='') as fh:
            w = csv.DictWriter(fh, fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)
    print('rater pairs:', len(pick))

if __name__ == '__main__':
    ap = argparse.ArgumentParser(); ap.add_argument('kind', choices=['ast', 'raters']); ap.add_argument('--n', type=int, default=30)
    a = ap.parse_args(); ast_sheet(a.n) if a.kind == 'ast' else rater_sheet(a.n)
