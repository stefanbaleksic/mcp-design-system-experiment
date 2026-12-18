"""Pilot tasks v3 (5). As v2, but against main sample v3; the Carbon composite pool in the v11 Storybook (5 stories) is fully
used by the main sample, so Carbon gets 3 komponenta tasks and no kompozicija. Pilot tasks (5), drawn only from eligible stories NOT in the main sample, so the pilot does not tune the method on main tasks.
HDS: 1 komponenta + 1 kompozicija (one of the two unused validation forms); Carbon: 2 komponenta + 1 kompozicija. Seed 42."""
import csv, random, importlib.util, sys
spec=importlib.util.spec_from_file_location('d','draw_tasks_v2.py')
src=open('draw_tasks_v2.py').read().split("sample=[]")[0]   # reuse rules and pools, not the main draw
ns={}; exec(src, ns)
main={(r['system'],r['file'],r['story']) for r in csv.DictReader(open('task_sample_v3.csv'))}
main_folders={(r['system'],r['file'].split('/')[1]) for r in csv.DictReader(open('task_sample_v3.csv')) if r['file'].startswith('components/')}
main_v2={(r['system'],r['file'],r['story']) for r in csv.DictReader(open('task_sample_v2.csv'))}
main_folders_v2={(r['system'],r['file'].split('/')[1]) for r in csv.DictReader(open('task_sample_v2.csv')) if r['file'].startswith('components/')}
ns3={}; exec(open('draw_tasks_v3.py').read().split('carb_pool_v3 =')[0], ns3); in_v11=ns3['in_v11']   # rules A and B
rows=ns['rows']; eligible=ns['eligible']; folder=ns['folder']
pilot=[]
# kompozicija
hv=[r for r in rows if r['system']=='HDS' and r['file'].startswith('examples/forms/') and (r['system'],r['file'],r['story']) not in main_v2]
pilot.append(('HDS','kompozicija',random.Random('42-pilot-HDS-komp').choice(sorted(hv,key=lambda r:r['story']))))
# Carbon: no v11 composite left outside the main sample (see draw_tasks_v3.py)
# komponenta: folders not used in the main sample
for sysn,n in (('HDS',1),('Carbon',3)):
    # keep the v2 pilot order (pool defined against the v2 main sample), skip folders now used by main v3
    pool=[r for r in rows if r['system']==sysn and eligible(r) and (sysn,folder(r)) not in main_folders_v2 and (sysn,r['file'],r['story']) not in main_v2]
    pool.sort(key=lambda r:(r['file'],r['story'])); random.Random(f'42-pilot-{sysn}-komp').shuffle(pool)
    seen=set()
    for r in pool:
        if folder(r) in seen or (sysn,folder(r)) in main_folders or (sysn,r['file'],r['story']) in main or not in_v11(r, sysn): continue
        seen.add(folder(r)); pilot.append((sysn,'komponenta',r))
        if len(seen)==n: break
with open('pilot_tasks_v3.csv','w',newline='') as fh:
    w=csv.writer(fh); w.writerow(['system','stratum','file','story'])
    for s,st,r in pilot: w.writerow([s,st,r['file'],r['story']])
print(open('pilot_tasks_v3.csv').read())
