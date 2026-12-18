"""MCP experiment: story inventory and stratified random draw of tasks (rules: infoteh-2027-mcp-plan.md, 7b, approved 2026-12-18)."""
import re, glob, csv, json, random, hashlib, sys
INPUTS={'TextInput','TextArea','Select','Checkbox','CheckboxGroup','RadioButton','RadioButtonGroup','RadioGroup','DatePicker','DatePickerInput',
        'NumberInput','PasswordInput','ComboBox','Dropdown','MultiSelect','FilterableMultiSelect','Toggle','Slider','Search','FileUploader',
        'FileInput','PhoneInput','DateInput','TimeInput','SelectionGroup','SearchInput','Combobox','TimePicker','PhoneNumberInput'}
FORMISH={'Form','FormGroup','Fieldset'}
NAV={'Header','Navigation','HeaderName','SideNav','UIShell','Footer','Breadcrumbs','Breadcrumb','Koros','Hero','HeaderNavigation','HeaderMenu','Tabs','SideNavigation'}
LAYOUT={'Grid','Column','Row','Stack','Layer','FlexGrid','Theme','Section','Container','Fragment','React','Story','Meta'}
EXCL=re.compile(r'playground|test|\bdev\b|_dev|sandbox|unstable|deprecated|experimental|feature.?flag|\bRTL\b|rtl|skeleton|withlayer|with.?layer|ailabel|ai.?label|\bslug\b|icon|token',re.I)
def inventory(root, system):
    out=[]
    for f in sorted(glob.glob(root+'/**/*.stories.*',recursive=True)):
        if f.endswith(('.scss','.mdx','.css')) or '/node_modules/' in f: continue
        rel=f.split('/src/',1)[1]
        if not rel.startswith(('components/','examples/')): continue
        s=open(f,encoding='utf-8',errors='replace').read()
        title=(re.search(r"title:\s*['\"]([^'\"]+)",s) or [None,''])[1]
        idx=[(m.start(),m.group(1)) for m in re.finditer(r'^export\s+const\s+([A-Za-z0-9_]+)',s,re.M) if m.group(1)!='default']
        for i,(pos,name) in enumerate(idx):
            body=s[pos: idx[i+1][0] if i+1<len(idx) else len(s)]
            tags=set(re.findall(r'<([A-Z][A-Za-z0-9]*)',body))-LAYOUT
            nin=len(tags & INPUTS); excl=bool(EXCL.search(name) or EXCL.search(title) or EXCL.search(rel))
            ext=bool(re.search(r'fetch\(|axios|https?://(?!www\.w3)',body))
            if rel.startswith('examples/') or (len(tags)>=5 and tags & NAV): stratum='ekran'
            elif nin>=2 or tags & FORMISH: stratum='forma'
            else: stratum='komponenta'
            out.append(dict(system=system,file=rel,title=title,story=name,tags=' '.join(sorted(tags)),n_inputs=nin,
                            stratum=stratum,excluded=excl or ext,excl_reason=('rule' if excl else '')+(' external' if ext else '')))
    return out
rows=inventory('hds/packages/react/src','HDS')+inventory('carbon/packages/react/src','Carbon')
with open('story_inventory.csv','w',newline='') as fh:
    w=csv.DictWriter(fh,fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)
draw=[]
for system in ('Carbon','HDS'):
    for stratum in ('komponenta','forma','ekran'):
        pool=[r for r in rows if r['system']==system and r['stratum']==stratum and not r['excluded']]
        rng=random.Random(f'42-{system}-{stratum}'); order=pool[:]; rng.shuffle(order)
        for rank,r in enumerate(order,1):
            draw.append(dict(r,rank=rank,pool_size=len(pool)))
with open('story_draw_order.csv','w',newline='') as fh:
    w=csv.DictWriter(fh,fieldnames=list(draw[0])); w.writeheader(); w.writerows(draw)
from collections import Counter
print(Counter((r['system'],r['stratum']) for r in rows if not r['excluded']))
