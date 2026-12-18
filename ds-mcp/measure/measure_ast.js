// Primary outcome of the MCP experiment: classify every JSX element in an agent's output.
// Usage: node measure_ast.js <system: carbon|hds> <output dir> [--elements out.csv]
// Prints one JSON object (run-level counts). With --elements, writes one row per JSX element.
//
// Element classes (fixed before the pilot; see the protocol):
//   ds         a component imported from the design-system package (also Parent.Child of such an import)
//   ds_icon    an icon of the system (@carbon/icons-react, or an hds-react Icon* export)
//   native_ui  a native HTML element that the system has a component for (NATIVE_UI list below)
//   native_box a generic native container or text element (div, span, p, section, ...)
//   local      a PascalCase component defined in the output itself
//   other_lib  a PascalCase component imported from any other package
//   unknown    a PascalCase name with no import or definition found
//   ds_invalid imported from the design-system package but not one of its exports (only with --api); not in the numerator
// Fragments (<>, React.Fragment) are not elements.
// Static count: an element inside .map() counts once.
const fs = require('fs');
const path = require('path');
const parser = require('@babel/parser');
const traverse = require('@babel/traverse').default;

const [system, dir, ...rest] = process.argv.slice(2);
const opt = (k) => { const i = rest.indexOf(k); return i >= 0 ? rest[i + 1] : null; };
const elementsOut = opt('--elements');
// --api data/<system>.json: names of real exports. A DS import that is not a real export is `ds_invalid` (hallucinated).
const apiFile = opt('--api');
const realNames = apiFile ? new Set(JSON.parse(fs.readFileSync(apiFile, 'utf8')).components.map((c) => c.name)) : null;
const DS_PKGS = { carbon: [/^@carbon\/react(\/|$)/], hds: [/^hds-react(\/|$)/] }[system];
const ICON_PKGS = { carbon: [/^@carbon\/icons-react(\/|$)/], hds: [] }[system];
if (!DS_PKGS) { console.error('system must be carbon or hds'); process.exit(2); }

// Native elements with a design-system counterpart in both systems (interactive, form, feedback, structure).
const NATIVE_UI = new Set(['button', 'a', 'input', 'select', 'option', 'textarea', 'label', 'fieldset', 'legend', 'form',
  'table', 'thead', 'tbody', 'tr', 'th', 'td', 'nav', 'header', 'footer', 'dialog', 'details', 'summary', 'progress',
  'ul', 'ol', 'li', 'h1', 'h2', 'h3', 'h4', 'h5', 'h6', 'hr', 'img', 'svg']);

function files(d) {
  const out = [];
  for (const e of fs.readdirSync(d, { withFileTypes: true })) {
    if (['node_modules', 'dist', 'build', '.git'].includes(e.name)) continue;
    const p = path.join(d, e.name);
    if (e.isDirectory()) out.push(...files(p));
    else if (/\.(jsx|tsx|js|ts)$/.test(e.name) && !/\.(test|spec|stories|d)\./.test(e.name) && !/vite\.config/.test(e.name)
             && !(d === dir && /^main\.(tsx|jsx)$/.test(e.name))) out.push(p);   // src/main.tsx is the scaffold entry, not agent output
  }
  return out;
}

const counts = { ds: 0, ds_invalid: 0, ds_icon: 0, native_ui: 0, native_box: 0, local: 0, other_lib: 0, unknown: 0 };
const dsNames = new Map(); // component -> count
const rows = [];
const parseErrors = [];
const srcFiles = fs.existsSync(dir) ? files(dir) : [];

for (const f of srcFiles) {
  const code = fs.readFileSync(f, 'utf8');
  let ast;
  try {
    ast = parser.parse(code, { sourceType: 'module', plugins: ['jsx', 'typescript'], errorRecovery: true });
  } catch (e) { parseErrors.push({ file: path.relative(dir, f), error: String(e.message).slice(0, 200) }); continue; }
  const imports = new Map(); // local name -> {source, imported}
  const localDefs = new Set();
  traverse(ast, {
    ImportDeclaration(p) {
      const src = p.node.source.value;
      for (const s of p.node.specifiers) {
        imports.set(s.local.name, { source: src, imported: s.type === 'ImportSpecifier' ? (s.imported.name || s.imported.value) : s.type });
      }
    },
    FunctionDeclaration(p) { if (p.node.id && /^[A-Z]/.test(p.node.id.name)) localDefs.add(p.node.id.name); },
    ClassDeclaration(p) { if (p.node.id && /^[A-Z]/.test(p.node.id.name)) localDefs.add(p.node.id.name); },
    VariableDeclarator(p) { if (p.node.id.type === 'Identifier' && /^[A-Z]/.test(p.node.id.name)) localDefs.add(p.node.id.name); },
  });
  const isFrom = (src, pats) => pats.some((re) => re.test(src));
  traverse(ast, {
    JSXOpeningElement(p) {
      const n = p.node.name;
      let full, root;
      if (n.type === 'JSXIdentifier') { full = root = n.name; }
      else if (n.type === 'JSXMemberExpression') {
        const parts = []; let x = n;
        while (x.type === 'JSXMemberExpression') { parts.unshift(x.property.name); x = x.object; }
        parts.unshift(x.name); full = parts.join('.'); root = parts[0];
      } else { full = root = `${n.namespace.name}:${n.name.name}`; }
      if (full === 'Fragment' || full === 'React.Fragment') return;
      let cls, origin = '';
      const imp = imports.get(root);
      if (/^[a-z]/.test(root) && !imp) {
        cls = NATIVE_UI.has(root) ? 'native_ui' : 'native_box';
      } else if (imp && isFrom(imp.source, DS_PKGS)) {
        const name = imp.imported === 'ImportNamespaceSpecifier' ? full.split('.').slice(1).join('.') : (imp.imported === 'ImportDefaultSpecifier' ? full : [imp.imported, ...full.split('.').slice(1)].join('.'));
        cls = (system === 'hds' && /^Icon[A-Z]/.test(name)) ? 'ds_icon' : 'ds';
        if (realNames && !realNames.has(name)) cls = cls === 'ds' ? 'ds_invalid' : 'ds_icon';
        origin = name;
        if (cls === 'ds') dsNames.set(name, (dsNames.get(name) || 0) + 1);
      } else if (imp && isFrom(imp.source, ICON_PKGS)) { cls = 'ds_icon'; origin = imp.imported; }
      else if (imp && !imp.source.startsWith('.')) { cls = 'other_lib'; origin = imp.source; }
      else if (localDefs.has(root) || (imp && imp.source.startsWith('.'))) { cls = 'local'; }
      else { cls = 'unknown'; }
      counts[cls]++;
      if (elementsOut) rows.push([path.relative(dir, f), p.node.loc ? p.node.loc.start.line : '', full, cls, origin]);
    },
  });
}

const denom = counts.ds + counts.ds_invalid + counts.native_ui + counts.local + counts.other_lib + counts.unknown;
const res = {
  system, files: srcFiles.length, parse_errors: parseErrors, counts,
  elements_total: Object.values(counts).reduce((a, b) => a + b, 0),
  ds_share_primary: denom ? counts.ds / denom : null,          // DS / (DS + ds_invalid + native_ui + local + other_lib + unknown)
  ds_share_all: (() => { const t = Object.values(counts).reduce((a, b) => a + b, 0) - counts.ds_icon; return t ? counts.ds / t : null; })(),
  ds_components_distinct: dsNames.size,
  ds_components: Object.fromEntries([...dsNames.entries()].sort()),
};
if (elementsOut) fs.writeFileSync(elementsOut, ['file,line,element,class,origin', ...rows.map((r) => r.map((x) => `"${String(x).replace(/"/g, '""')}"`).join(','))].join('\n') + '\n');
console.log(JSON.stringify(res));
