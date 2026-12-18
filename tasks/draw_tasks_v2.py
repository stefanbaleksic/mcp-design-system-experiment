"""MCP experiment, task draw v2 (18 Dec 2026). Strata: komponenta (random, seed 42, one story per component folder) and
kompozicija (HDS: census of verified composite stories; Carbon: random draw of the same number from its verified pool).
Eligibility: rules 7b + the component folder is exported (not commented, not unstable/preview/deprecated) from the package entry."""
import csv, json, re, glob, random, os
rows=[r for r in csv.DictReader(open('story_inventory_v2.csv'))]
EXP={k:set(v) for k,v in json.load(open('exported_dirs.json')).items()}
UTIL={'login','internal','FeatureFlags','ClassPrefix','IdPrefix','ErrorBoundary','Portal','LayoutDirection','Theme','Layer','AISkeleton','AILabel',
      'SkeletonIcon','SkeletonPlaceholder','SkeletonText','Icon','Grid','Stack','Layout','Text','DataTableSkeleton','ChatButton','Copy','IconIndicator','ShapeIndicator'}
def folder(r): return r['file'].split('/')[1] if r['file'].startswith('components/') else None
def eligible(r):
    if r['excluded']=='True': return False
    f=folder(r)
    if f is None: return False
    return f in EXP[r['system']] and f not in UTIL
# composite candidates (verified by reading the story code and its imports)
HDS_COMP=[('examples/forms/validationStatic.stories.tsx','Static'),('examples/forms/validationHybrid.stories.tsx','Hybrid'),
          ('examples/forms/validationDynamic.stories.tsx','Dynamic'),('components/stepper/Stepper.stories.tsx','SimpleFormExample'),
          ('components/dialog/Dialog.stories.tsx','Default'),('components/fieldset/Fieldset.stories.tsx','WithSelectionGroup'),
          ('components/header/Header.stories.tsx','WithFullFeatures'),('components/hero/Hero.stories.tsx','EmbeddedToPage'),
          ('components/cookieConsent/CookieConsent.stories.tsx','SettingsPage')]
VALIDATION={'Static','Hybrid','Dynamic'}   # one form shown with three validation timings: counted once
ALLOWED={'react','@carbon/react','@carbon/react/icons','@carbon/icons-react','classnames','prop-types','storybook/actions'}
NOT_SCREEN={'DateTimeFormat','makeDraggable','Carousel'}   # utility demos, not screens
def carbon_example_ok(ex):
    ext=set()
    for f in glob.glob(f'carbon/packages/react/src/examples/{ex}/**/*.*',recursive=True):
        if f.endswith(('.js','.jsx','.ts','.tsx')) and '.stories.' not in f or f.endswith('.stories.js'):
            ext|=set(re.findall(r"from\s+'([^.][^']*)'",open(f,encoding='utf-8',errors='replace').read()))
    ok = ext<=ALLOWED and ex not in NOT_SCREEN
    return ok, sorted(ext)
CARB_EXTRA=[('components/PageHeader/PageHeader.stories.js','Default'),('components/UIShell/UIShell.HeaderBase.stories.js','HeaderWNavigationAndActions'),
            ('components/Modal/Modal.stories.js','Default'),('components/ComposedModal/ComposedModal.stories.js','WithScrollingContent'),
            ('components/Tearsheet/Tearsheet.stories.js','Default')]
log=[]
carb_pool=[]
for ex in sorted({r['file'].split('/')[1] for r in rows if r['system']=='Carbon' and r['file'].startswith('examples/')}):
    ok,used=carbon_example_ok(ex); log.append(('Carbon example',ex,ok,' '.join(used)))
    if ok:
        st=[r for r in rows if r['system']=='Carbon' and r['file'].startswith(f'examples/{ex}/') and r['excluded']=='False']
        if st: carb_pool.append(st)
for f,s in CARB_EXTRA:
    st=[r for r in rows if r['system']=='Carbon' and r['file']==f and r['story']==s]
    if st: carb_pool.append(st)
rng=random.Random('42-HDS-validation'); val_pick=rng.choice(sorted(VALIDATION))
hds_comp=[r for r in rows if r['system']=='HDS' and (r['file'],r['story']) in HDS_COMP and (r['story'] not in VALIDATION or r['story']==val_pick)]
K=len(hds_comp)
rng=random.Random('42-Carbon-kompozicija'); order=carb_pool[:]; rng.shuffle(order)
carb_comp=[]
for grp in order[:K]:
    carb_comp.append(random.Random('42-'+grp[0]['file']).choice(grp))
sample=[]
for sysn,comp in (('HDS',hds_comp),('Carbon',carb_comp)):
    for r in comp: sample.append(dict(system=sysn,stratum='kompozicija',file=r['file'],story=r['story']))
    taken={(r['file'],r['story']) for r in comp}
    pool=[r for r in rows if r['system']==sysn and eligible(r) and (r['file'],r['story']) not in taken]
    rng=random.Random(f'42-{sysn}-komponenta'); pool.sort(key=lambda r:(r['file'],r['story'])); rng.shuffle(pool)
    seen=set(); n_need=36-len(comp)
    for r in pool:
        if folder(r) in seen: continue
        seen.add(folder(r)); sample.append(dict(system=sysn,stratum='komponenta',file=r['file'],story=r['story']))
        if len(seen)==n_need: break
with open('task_sample_v2.csv','w',newline='') as fh:
    w=csv.DictWriter(fh,fieldnames=['system','stratum','file','story']); w.writeheader(); w.writerows(sample)
with open('task_draw_log_v2.tsv','w') as fh:
    for x in log: fh.write('\t'.join(map(str,x))+'\n')
    fh.write(f'HDS validation pick\t{val_pick}\nkompozicija per system\t{K}\nCarbon composite pool size\t{len(carb_pool)}\n')
from collections import Counter
print(Counter((x['system'],x['stratum']) for x in sample)); print('Carbon composite pool',len(carb_pool),'HDS validation pick',val_pick)
