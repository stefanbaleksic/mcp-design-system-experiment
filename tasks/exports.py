import re, glob, json
def names(root):
    N=set()
    for f in glob.glob(root+'/components/**/*.*',recursive=True):
        if re.search(r'\.(stories|test|spec)\.|__tests__|\.d\.ts$|\.scss$|\.css$|\.mdx?$',f) or not f.endswith(('.ts','.tsx','.js','.jsx')): continue
        s=open(f,encoding='utf-8',errors='replace').read()
        N|=set(re.findall(r'export\s+(?:default\s+)?(?:const|function|class)\s+([A-Z][A-Za-z0-9]*)',s))
        for grp in re.findall(r'export\s*\{([^}]*)\}',s):
            for part in grp.split(','):
                part=part.strip().split(' as ')[-1].strip()
                if re.match(r'^[A-Z][A-Za-z0-9]*$',part): N.add(part)
    return sorted(n for n in N if not n.startswith('Icon') and not n.endswith(('Props','Type','Types','Context','Provider','Data','Options','Config','State')))
E={'HDS':names('hds/packages/react/src'),'Carbon':names('carbon/packages/react/src')}
json.dump(E,open('ds_exports.json','w'),indent=0)
print({k:len(v) for k,v in E.items()}); print(E['HDS'][:60])
