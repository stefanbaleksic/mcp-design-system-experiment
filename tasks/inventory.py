import os,re,glob,json,csv,sys
INPUTS={'TextInput','TextArea','Select','Checkbox','CheckboxGroup','RadioButton','RadioButtonGroup','RadioGroup','DatePicker','DatePickerInput','NumberInput','PasswordInput','ComboBox','Dropdown','MultiSelect','FilterableMultiSelect','Toggle','Slider','Search','FileUploader','FileInput','PhoneInput','DateInput','TimeInput','SelectionGroup','Fieldset','Form','FormGroup','ToggleButton','SearchInput','RadioButtonGroup','Combobox','NumberInput','TextArea'}
LAYOUT={'Grid','Column','Row','Stack','Layer','FlexGrid','Theme','Section','Container','Fragment','div','span','p','h1','h2','h3','Heading'}
EXCL=re.compile(r'(playground|test|_?dev|sandbox|unstable|deprecated|experimental|skeleton|withlayer|withAILabel|AILabel|Slug|feature.?flag|RTL)',re.I)
def stories(root, system):
    out=[]
    for f in sorted(glob.glob(root+'/**/*.stories.*',recursive=True)):
        if f.endswith(('.scss','.mdx')) or '/node_modules/' in f: continue
        s=open(f,encoding='utf-8',errors='replace').read()
        title=(re.search(r"title:\s*['\"]([^'\"]+)",s) or [None,''])[1]
        idx=[(m.start(),m.group(1)) for m in re.finditer(r'^export\s+const\s+([A-Za-z0-9_]+)',s,re.M)]
        idx=[x for x in idx if x[1]!='default']
        for i,(pos,name) in enumerate(idx):
            body=s[pos: idx[i+1][0] if i+1<len(idx) else len(s)]
            tags=set(re.findall(r'<([A-Z][A-Za-z0-9]*)',body))
            fam=tags-LAYOUT
            nin=len(tags & INPUTS)
            rel=f.split('/src/',1)[1]
            in_examples=rel.startswith(('examples','patterns','templates'))
            excluded = bool(EXCL.search(name)) or bool(EXCL.search(title)) or 'deprecated' in rel.lower() or 'unstable' in rel.lower()
            if in_examples or len(fam)>=5: stratum='ekran'
            elif nin>=2 or 'Form' in tags: stratum='forma'
            else: stratum='komponenta'
            out.append(dict(system=system,file=rel,title=title,story=name,n_tags=len(fam),n_inputs=nin,stratum=stratum,excluded=excluded))
    return out
rows=stories('hds/packages/react/src','HDS')+stories('carbon/packages/react/src','Carbon')
w=csv.DictWriter(open('/home/claude/mcp/story_inventory_draft.csv','w',newline=''),fieldnames=list(rows[0].keys())); w.writeheader(); w.writerows(rows)
from collections import Counter
for sysn in ('HDS','Carbon'):
    r=[x for x in rows if x['system']==sysn]
    print(sysn,'all',len(r),'excluded',sum(x['excluded'] for x in r), 'eligible by stratum',Counter(x['stratum'] for x in r if not x['excluded']))
