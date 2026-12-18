"""Write DESIGN.md (Google Labs DESIGN.md format, version alpha) for each system,
from the same data files that the MCP server uses (data/<system>.json). No other source.

Content rules (so that DESIGN.md and the MCP server carry the same facts):
- Tokens: all colour, spacing and typography tokens of data/<system>.json, with their CSS names.
- Components: every non-icon, non-context component, with its import, required props and own prop names.
  Types and descriptions of props are left out because a DESIGN.md is read whole into the context;
  the MCP server gives them on request. This difference is part of the condition, and is reported.
- Prose: fixed template sentences only. No design rationale is invented.
Mapping choices (reported): `primary` = Carbon `--cds-button-primary`; HDS `--color-bus` (HDS brand colour).
"""
import json, os, re

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, 'designmd')
os.makedirs(OUT, exist_ok=True)
PRIMARY = {'carbon': '--cds-button-primary', 'hds': '--color-bus'}
LABEL = {'carbon': 'Carbon Design System', 'hds': 'Helsinki Design System'}

def key(name):
    k = name.lstrip('$-')
    k = re.sub(r'^(cds-)', '', k)
    return re.sub(r'[^a-z0-9-]', '-', k.lower())

def q(v):
    return '"' + str(v).replace('"', '\\"') + '"'

def typography_entries(sysid, toks):
    out = {}
    if sysid == 'carbon':
        for t in toks:
            if t['group'] != 'typography':
                continue
            props = dict(x.split(': ', 1) for x in t['value'].split('; ') if ': ' in x)
            e = {}
            if 'font-family' in props: e['fontFamily'] = props['font-family']
            if 'font-size' in props: e['fontSize'] = props['font-size']
            if 'font-weight' in props: e['fontWeight'] = props['font-weight']
            if 'line-height' in props: e['lineHeight'] = props['line-height']
            ls = props.get('letter-spacing')
            if ls and ls != '0': e['letterSpacing'] = ls
            if 'fontSize' in e and re.match(r'^[0-9.]+(px|rem|em)$', e['fontSize']):
                out[key(t['name'])] = e
    else:
        fam = next((t['value'] for t in toks if t['name'] == '--font-default'), None)
        for t in toks:
            m = re.match(r'^--fontsize-(.+)$', t['name'])
            if m:
                e = {'fontSize': t['value']}
                if fam: e['fontFamily'] = fam.split(',')[0].strip()
                out[m.group(1)] = e
    return out

for sysid in ('carbon', 'hds'):
    d = json.load(open(os.path.join(HERE, 'data', f'{sysid}.json')))
    toks = d['tokens']
    raw = {t['name']: t['value'] for t in toks if t['group'] == 'color'}
    def resolve(v, depth=0):
        m = re.match(r'^var\((--[A-Za-z0-9-]+)\s*(?:,\s*(.+))?\)$', v.strip())
        if not m or depth > 5:
            return v
        if m.group(1) in raw:
            return resolve(raw[m.group(1)], depth + 1)
        return resolve(m.group(2), depth + 1) if m.group(2) else v
    is_color = lambda v: bool(re.match(r'^(#[0-9a-fA-F]{3,8}|rgba?\(|hsla?\(|transparent$)', v))
    colors = {}
    for n, v in raw.items():
        rv = resolve(v)
        if is_color(rv):
            colors[key(n)] = rv
    prim = next(t['value'] for t in toks if t['name'] == PRIMARY[sysid])
    spacing = {key(t['name']): t['value'] for t in toks if t['group'] == 'spacing'
               and re.match(r'^-?[0-9.]+(px|rem|em)$', t['value']) and not t['value'].startswith('999999')}
    typo = typography_entries(sysid, toks)
    comps = [c for c in d['components'] if c['kind'] in ('component', 'compound') and not c['deprecated']]

    L = []
    L += ['---', 'version: alpha', f'name: {q(LABEL[sysid] + " " + d["version"])}',
          f'description: {q("Tokens and React components of " + d["package"] + " " + d["version"] + ", generated from the package.")}',
          'omitted:', '  - section: rounded', '    reason: "Not published as tokens by the package"',
          '  - section: motion', '    reason: "Not included in this experiment"', '---', '',
          f'# {LABEL[sysid]}', '',
          '## Overview', '',
          f'Build the user interface with the React components of `{d["package"]}` {d["version"]}. '
          f'Import them from `{d["import_from"]}`. Use the design tokens below for colours, spacing and type '
          'instead of hard-coded values. Use a component of the system when one exists for the element.', '',
          '## Colors', '',
          'Each colour token is a CSS custom property of the system. Use it as `var(--<name>)`'
          + (' with the `--cds-` prefix (for example `var(--cds-text-primary)`). ' if sysid == 'carbon' else ' (for example `var(--color-bus)`). ')
          + f'`primary` is `{PRIMARY[sysid]}`.', '', '```yaml', 'colors:', f'  primary: {q(prim)}']
    L += [f'  {k}: {q(v)}' for k, v in colors.items()]
    L += ['```', '', '## Typography', '']
    if sysid == 'carbon':
        L += ['Carbon type styles. They are not CSS custom properties: apply the values, or use Carbon components (for example `Heading`).', '']
    else:
        L += ['Font sizes are CSS custom properties `--fontsize-<name>`; line heights are `--lineheight-s|m|l|xl`.', '']
    L += ['```yaml', 'typography:']
    for k, e in typo.items():
        L.append(f'  {k}:')
        L += [f'    {a}: {q(b) if a in ("fontFamily",) or not re.match(r"^[0-9.]+$", str(b)) else b}' for a, b in e.items()]
    L += ['```', '', '## Layout', '']
    L += (['Spacing scale `$spacing-01` to `$spacing-13` (values below; no CSS custom property). '
           'Layout tokens with the `--cds-` prefix are CSS custom properties. Use the `Grid` and `Column` components for page layout.', '']
          if sysid == 'carbon' else
          ['Spacing tokens are CSS custom properties `--spacing-<name>`; container widths are `--container-width-<name>`.', ''])
    L += ['```yaml', 'spacing:'] + [f'  {k}: {q(v)}' for k, v in spacing.items()] + ['```', '']
    shadows = [t for t in toks if t['group'] == 'shadow']
    if shadows:
        L += ['## Elevation & Depth', ''] + [f'- `{t["name"]}`: `{t["value"]}`' for t in shadows] + ['']
    L += ['## Components', '',
          f'{len(comps)} components. Import: `import {{ Name }} from \'{d["import_from"]}\';`. '
          'Compound components (`Parent.Child`) are used as members of the parent. '
          'For each component: required props first, then the other own props. HTML attributes are accepted and not listed.', '']
    for c in comps:
        req = [p['name'] for p in c['props'] if p['required']]
        opt = [p['name'] for p in c['props'] if not p['required'] and not p['deprecated']]
        L.append(f'- `{c["name"]}`' + (f' — required: {", ".join(req)}' if req else '') + (f'; props: {", ".join(opt)}' if opt else ''))
    L += ['']
    text = '\n'.join(L)
    open(os.path.join(OUT, f'DESIGN.{sysid}.md'), 'w').write(text)
    print(sysid, 'chars', len(text), 'approx tokens', len(text) // 4, 'colors', len(colors), 'typo', len(typo), 'spacing', len(spacing), 'components', len(comps))
