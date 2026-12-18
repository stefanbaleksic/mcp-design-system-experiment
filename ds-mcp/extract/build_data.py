"""Build the data files that the MCP server and DESIGN.md use, from the pinned packages only.

Inputs: carbon_api.json, hds_api.json (from extract_api.js) and the shipped CSS of each system.
Output: data/carbon.json, data/hds.json with
  components: name, kind (component | compound | context | icon), description, props
  tokens: CSS custom properties defined on :root in the shipped CSS, with value and group
Examples are NOT taken from Storybook stories (the stories are the tasks of the experiment).
"""
import json, os, re, hashlib

HERE = os.path.dirname(os.path.abspath(__file__))
NM = os.path.join(HERE, 'node_modules')
SYSTEMS = {
    'carbon': {'api': 'carbon_api.json', 'import_from': '@carbon/react',
               'css': ['@carbon/styles/css/styles.css'], 'selectors': [':root', '.cds--white']},
    'hds': {'api': 'hds_api.json', 'import_from': 'hds-react',
            'css': ['hds-design-tokens/lib/all.css'], 'selectors': [':root']},
}

def kind_of(name, comp):
    base = name.split('.')[0]
    if base.endswith('Context') or name.endswith(('.Provider', '.Consumer')):
        return 'context'
    if re.match(r'^Icon[A-Z]', base):
        return 'icon'
    return 'compound' if '.' in name else 'component'

def root_vars(css, selectors):
    """Custom properties declared in rule blocks whose whole selector is one of `selectors`
    (Carbon: the default white theme class; HDS: :root). First value wins."""
    out = {}
    alt = '|'.join(re.escape(x) for x in selectors)
    for m in re.finditer(r'(?:^|(?<=[};]))\s*(?:' + alt + r')\s*\{([^}]*)\}', css):
        for d in re.finditer(r'(--[A-Za-z0-9_-]+)\s*:\s*([^;]+);', m.group(1)):
            out.setdefault(d.group(1), d.group(2).strip())
    return out

def group_of(var, system):
    n = var[2:]
    if system == 'carbon':
        n = n[len('cds-'):] if n.startswith('cds-') else n
    for g, pat in [('color', r'^(color|background|layer|field|border|text|link|icon|support|focus|interactive|highlight|overlay|toggle|skeleton|ai|chat|button|notification|tag|syntax)'),
                   ('spacing', r'^(spacing|layout|container|fluid-spacing)'),
                   ('typography', r'^(font|body|heading|label|helper|code|caption|legal|display|quotation|productive|expressive|line-?height|fontsize)'),
                   ('breakpoint', r'^breakpoint'), ('shadow', r'^(shadow|box-shadow)'),
                   ('motion', r'^(duration|easing|motion)')]:
        if re.match(pat, n):
            return g
    return 'other'

def minimal_example(import_from, comp):
    """A minimal JSX usage made only from the component's required props (no Storybook content)."""
    base = comp['name'].split('.')[0]
    req = [p for p in comp['props'] if p['required'] and p['name'] != 'children']
    attrs = []
    for p in req:
        t = p['type']
        if t == 'string' or t.startswith('string'):
            attrs.append(f'{p["name"]}="…"')
        elif t in ('number',):
            attrs.append(f'{p["name"]}={{0}}')
        elif t in ('boolean',):
            attrs.append(f'{p["name"]}')
        else:
            attrs.append(f'{p["name"]}={{/* {t[:60]} */}}')
    a = (' ' + ' '.join(attrs)) if attrs else ''
    return f"import {{ {base} }} from '{import_from}';\n\n<{comp['name']}{a} />"

os.makedirs(os.path.join(HERE, 'data'), exist_ok=True)
for sysid, cfg in SYSTEMS.items():
    api = json.load(open(os.path.join(HERE, cfg['api'])))
    comps = []
    for c in api['components']:
        k = kind_of(c['name'], c)
        c2 = {'name': c['name'], 'kind': k, 'description': c['description'], 'deprecated': c['deprecated'],
              'props': c['props'], 'inherited_props_n': c['inherited_props_n']}
        if k in ('component', 'compound'):
            c2['example'] = minimal_example(cfg['import_from'], c)
        comps.append(c2)
    tokens = {}
    css_sha = {}
    for rel in cfg['css']:
        p = os.path.join(NM, rel)
        css = open(p, encoding='utf-8').read()
        css_sha[rel] = hashlib.sha256(css.encode()).hexdigest()
        for var, val in root_vars(css, cfg['selectors']).items():
            tokens.setdefault(var, {'name': var, 'value': val, 'group': group_of(var, sysid)})
    if sysid == 'carbon':
        for f in ('carbon_type_styles.json', 'carbon_spacing_scale.json'):
            for t in json.load(open(os.path.join(HERE, f))):
                tokens.setdefault(t['name'], t)
    out = {'system': sysid, 'package': api['package'], 'version': api['version'],
           'import_from': cfg['import_from'], 'css_sources': css_sha,
           'components': comps, 'tokens': sorted(tokens.values(), key=lambda t: t['name'])}
    json.dump(out, open(os.path.join(HERE, 'data', f'{sysid}.json'), 'w'), indent=1, ensure_ascii=False)
    from collections import Counter
    print(sysid, api['version'], Counter(c['kind'] for c in comps), 'tokens', len(tokens),
          Counter(t['group'] for t in tokens.values()))
