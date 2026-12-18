"""MCP experiment, task draw v3 (18 Dec 2026). Correction of v2 before any agent run.

Reason: the Carbon Storybook of commit f60c2c0 that matches @carbon/react 1.123.0 (v11) excludes the pattern examples that were
migrated from @carbon/ibm-products (packages/react/product-migrated-components.mjs: "v12-only; exclude from v11 Storybook").
All 9 Carbon examples of the v2 composite pool are in that list, so they are not part of the library version the agents get,
and they do not render in the v11 Storybook. New eligibility rule (added to rules 7b): the story must be in the index of the
Storybook built from the sampled commit (Carbon: v11 config `storybook build`; file carbon_v11_local_index.json).

Rule B (added the same day, after the reference renders, before any agent run): stories under the Storybook top-level titles
Preview, Deprecated, Hooks, Helpers and Utilities are excluded. Carbon marks `preview__*` components as preview (not stable) and
rule 7b already excludes experimental and deprecated stories; hooks, helpers and utilities are not UI components.
Found in the renders: Preview/Dialog, Preview/DatePicker and Preview/OverflowMenuV2 (renders a deprecation notice) were in the v2 sample.

Changes from v2, all deterministic:
 1. Carbon composite pool = v2 pool restricted to the v11 index -> 5 stories (the verified CARB_EXTRA list). Census, like HDS.
 2. Composites per system K = min(7, 5) = 5 (the number per system stays equal). HDS: 5 of its 7 composites, seed '42-HDS-kompozicija-v3'.
 3. Component stratum: 36 - 5 = 31 per system. The v2 component draw is kept unchanged (same pool, same shuffle);
    the 2 extra stories are the next ones in the same v2 order (one per component folder; composites skipped).
"""
import csv, json, random, re
src = open('draw_tasks_v2.py').read().split("sample=[]")[0]   # reuse v2 rules, pools and shuffles
ns = {}; exec(src, ns)
rows, eligible, folder = ns['rows'], ns['eligible'], ns['folder']
hds_comp_v2, carb_comp_v2 = ns['hds_comp'], ns['carb_comp']
IDX = {'Carbon': json.load(open('carbon_v11_local_index.json'))['entries'], 'HDS': json.load(open('hds_local_index.json'))['entries']}
NOT_LIBRARY = {'Preview', 'Deprecated', 'Hooks', 'Helpers', 'Utilities'}   # Storybook top-level titles that are not stable UI components
norm = lambda s: re.sub(r'[^a-z0-9]', '', s.lower())
def index_entry(r, sysn='Carbon'):
    m = [v for k, v in IDX[sysn].items() if v.get('type') == 'story' and v['importPath'].endswith('/' + r['file'])
         and norm(k.split('--')[1]) == norm(r['story'])]
    return m[0] if len(m) == 1 else None
def in_v11(r, sysn='Carbon'):
    """Rule A: the story is in the Storybook built from the sampled commit. Rule B: its top-level title is a stable UI component group."""
    e = index_entry(r, sysn)
    return bool(e) and e['title'].split('/')[0] not in NOT_LIBRARY

carb_pool_v3 = [g for g in ns['carb_pool'] if all(in_v11(r) for r in g)]
carb_comp = [random.Random('42-' + g[0]['file']).choice(g) for g in carb_pool_v3]
K = min(len(hds_comp_v2), len(carb_comp))
hds_sorted = sorted(hds_comp_v2, key=lambda r: (r['file'], r['story']))
hds_comp = sorted(random.Random('42-HDS-kompozicija-v3').sample(hds_sorted, K), key=lambda r: (r['file'], r['story']))
assert len(carb_comp) == K

sample, log = [], []
for sysn, comp, comp_v2 in (('HDS', hds_comp, hds_comp_v2), ('Carbon', carb_comp, carb_comp_v2)):
    for r in comp:
        sample.append(dict(system=sysn, stratum='kompozicija', file=r['file'], story=r['story']))
    # v2 component order, reproduced exactly (pool excludes the v2 composites, as in v2)
    taken_v2 = {(r['file'], r['story']) for r in comp_v2}
    pool = [r for r in rows if r['system'] == sysn and eligible(r) and (r['file'], r['story']) not in taken_v2]
    rng = random.Random(f'42-{sysn}-komponenta'); pool.sort(key=lambda r: (r['file'], r['story'])); rng.shuffle(pool)
    taken = {(r['file'], r['story']) for r in comp}
    seen, n_need, k = set(), 36 - K, 0
    for r in pool:
        if folder(r) in seen or (r['file'], r['story']) in taken: continue
        if not in_v11(r, sysn):
            log.append((f'{sysn} komponenta skipped (not in the built Storybook, or Preview/Deprecated/Hooks/Helpers/Utilities)', r['file'], r['story'])); continue
        seen.add(folder(r)); k += 1
        sample.append(dict(system=sysn, stratum='komponenta', file=r['file'], story=r['story'], v2_rank=k))
        if len(seen) == n_need: break

with open('task_sample_v3.csv', 'w', newline='') as fh:
    w = csv.DictWriter(fh, fieldnames=['system', 'stratum', 'file', 'story']); w.writeheader()
    w.writerows({k: v for k, v in s.items() if k != 'v2_rank'} for s in sample)
with open('task_draw_log_v3.tsv', 'w') as fh:
    fh.write(f'Carbon composite pool v2\t{len(ns["carb_pool"])}\nCarbon composite pool v3 (in v11 index)\t{len(carb_pool_v3)}\nK per system\t{K}\n')
    fh.write('HDS composites dropped\t' + '; '.join(f'{r["file"]}:{r["story"]}' for r in hds_comp_v2 if r not in hds_comp) + '\n')
    for x in log: fh.write('\t'.join(x) + '\n')
v2 = {(r['system'], r['file'], r['story']) for r in csv.DictReader(open('task_sample_v2.csv'))}
v3 = {(r['system'], r['file'], r['story']) for r in sample}
from collections import Counter
print(Counter((x['system'], x['stratum']) for x in sample))
print('removed from v2:', sorted(v2 - v3)); print('added in v3:', sorted(v3 - v2)); print(open('task_draw_log_v3.tsv').read())
