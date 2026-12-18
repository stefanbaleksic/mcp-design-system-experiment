"""Pilot tasks (5), drawn only from eligible stories NOT in the main sample, so the pilot does not tune the method on main tasks.
HDS: 1 komponenta + 1 kompozicija (one of the two unused validation forms); Carbon: 2 komponenta + 1 kompozicija. Seed 42."""
import csv, random, importlib.util, sys
spec=importlib.util.spec_from_file_location('d','draw_tasks_v2.py')
src=open('draw_tasks_v2.py').read().split("sample=[]")[0]   # reuse rules and pools, not the main draw
ns={}; exec(src, ns)
main={(r['system'],r['file'],r['story']) for r in csv.DictReader(open('task_sample_v2.csv'))}
main_folders={(r['system'],r['file'].split('/')[1]) for r in csv.DictReader(open('task_sample_v2.csv')) if r['file'].startswith('components/')}
rows=ns['rows']; eligible=ns['eligible']; folder=ns['folder']
pilot=[]
# kompozicija
hv=[r for r in rows if r['system']=='HDS' and r['file'].startswith('examples/forms/') and (r['system'],r['file'],r['story']) not in main]
pilot.append(('HDS','kompozicija',random.Random('42-pilot-HDS-komp').choice(sorted(hv,key=lambda r:r['story']))))
cp=[g for g in ns['carb_pool'] if not any(('Carbon',r['file'],r['story']) in main for r in g)]
cp.sort(key=lambda g:g[0]['file']); g=random.Random('42-pilot-Carbon-komp').choice(cp)
pilot.append(('Carbon','kompozicija',random.Random('42-'+g[0]['file']).choice(g)))
# komponenta: folders not used in the main sample
for sysn,n in (('HDS',1),('Carbon',2)):
    pool=[r for r in rows if r['system']==sysn and eligible(r) and (sysn,folder(r)) not in main_folders and (sysn,r['file'],r['story']) not in main]
    pool.sort(key=lambda r:(r['file'],r['story'])); random.Random(f'42-pilot-{sysn}-komp').shuffle(pool)
    seen=set()
    for r in pool:
        if folder(r) in seen: continue
        seen.add(folder(r)); pilot.append((sysn,'komponenta',r))
        if len(seen)==n: break
with open('pilot_tasks.csv','w',newline='') as fh:
    w=csv.writer(fh); w.writerow(['system','stratum','file','story'])
    for s,st,r in pilot: w.writerow([s,st,r['file'],r['story']])
print(open('pilot_tasks.csv').read())
