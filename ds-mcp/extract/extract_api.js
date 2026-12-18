// Extract the public component API of a React design-system package from its .d.ts files.
// Usage: node extract_api.js <package> <out.json>
// Output: [{name, kind, props:[{name, type, required, description, default, deprecated}], description}]
const ts = require('typescript');
const path = require('path');
const fs = require('fs');

const [pkg, out] = process.argv.slice(2);
const pkgDir = path.join(__dirname, 'node_modules', pkg);
const pkgJson = JSON.parse(fs.readFileSync(path.join(pkgDir, 'package.json'), 'utf8'));
const entry = path.join(pkgDir, pkgJson.types || pkgJson.typings);

const program = ts.createProgram([entry], {
  jsx: ts.JsxEmit.ReactJSX, strict: true, skipLibCheck: true, esModuleInterop: true,
  moduleResolution: ts.ModuleResolutionKind.Node10, baseUrl: __dirname,
});
const checker = program.getTypeChecker();
const sf = program.getSourceFile(entry);
const modSym = checker.getSymbolAtLocation(sf);
const exportsList = checker.getExportsOfModule(modSym);

const doc = (sym) => ts.displayPartsToString(sym.getDocumentationComment(checker)).trim();
const tag = (sym, name) => {
  const t = sym.getJsDocTags(checker).find((x) => x.name === name);
  return t ? (ts.displayPartsToString(t.text || []).trim() || true) : null;
};
const isPascal = (n) => /^[A-Z][A-Za-z0-9]*$/.test(n);
const REACT_INTERNAL = new Set(['children', 'key', 'ref']);

function componentProps(sym) {
  const decl = sym.valueDeclaration || (sym.declarations || [])[0];
  if (!decl) return null;
  const type = checker.getTypeOfSymbolAtLocation(sym, decl);
  const sigs = type.getCallSignatures();
  let propsType = null;
  if (sigs.length && sigs[0].parameters.length) {
    propsType = checker.getTypeOfSymbolAtLocation(sigs[0].parameters[0], decl);
  } else if (type.getConstructSignatures().length) {
    const inst = type.getConstructSignatures()[0].getReturnType();
    const p = inst.getProperty('props');
    if (p) propsType = checker.getTypeOfSymbolAtLocation(p, decl);
  } else {
    // ForwardRefExoticComponent / MemoExoticComponent: callable via (props) => ...
    const call = checker.getSignaturesOfType(type, ts.SignatureKind.Call);
    if (call.length && call[0].parameters.length) propsType = checker.getTypeOfSymbolAtLocation(call[0].parameters[0], decl);
  }
  if (!propsType) return null;
  const props = [];
  for (const p of checker.getPropertiesOfType(propsType)) {
    // Keep the package's own props; drop inherited DOM / React attribute props (counted separately).
    // A prop is own if any of its declarations is in the package, outside the package's shared
    // HTML-attribute helper files (hds-react: utils/commonHTMLAttributes). An own redeclaration of an
    // HTML attribute (for example a required `title`) counts as own.
    const decls = (p.declarations || []).filter((d) => {
      const f = d.getSourceFile().fileName;
      return f.includes(`node_modules/${pkg}/`) && !/commonHTMLAttributes/.test(f);
    });
    if (!decls.length) continue;
    const pd = decls[0];
    const t = pd ? checker.getTypeOfSymbolAtLocation(p, pd) : null;
    props.push({
      name: p.getName(),
      type: t ? checker.typeToString(t, undefined, ts.TypeFormatFlags.NoTruncation).slice(0, 400) : '',
      required: !(p.flags & ts.SymbolFlags.Optional),
      description: doc(p).slice(0, 600),
      default: tag(p, 'default'),
      deprecated: tag(p, 'deprecated') !== null,
    });
  }
  const inherited = checker.getPropertiesOfType(propsType).length - props.length;
  return { props, inherited_props_n: inherited };
}

const result = [];
for (let sym of exportsList) {
  const name = sym.getName();
  if (!isPascal(name)) continue;
  if (sym.flags & ts.SymbolFlags.Alias) sym = checker.getAliasedSymbol(sym);
  if (!(sym.flags & (ts.SymbolFlags.Value))) continue; // types/interfaces only
  const r = componentProps(sym);
  if (!r) continue;
  result.push({ name, description: doc(sym).slice(0, 800), deprecated: tag(sym, 'deprecated') !== null, ...r });
  // Compound sub-components such as Dialog.Header (static members that are themselves components).
  const decl = sym.valueDeclaration || (sym.declarations || [])[0];
  const t = checker.getTypeOfSymbolAtLocation(sym, decl);
  for (const m of checker.getPropertiesOfType(t)) {
    if (!isPascal(m.getName())) continue;
    const sub = componentProps(m);
    if (!sub) continue;
    result.push({ name: `${name}.${m.getName()}`, description: doc(m).slice(0, 800), deprecated: tag(m, 'deprecated') !== null, ...sub });
  }
}
result.sort((a, b) => a.name.localeCompare(b.name));
fs.writeFileSync(out, JSON.stringify({ package: pkg, version: pkgJson.version, components: result }, null, 1));
console.log(pkg, pkgJson.version, 'components', result.length,
  'with own props', result.filter((c) => c.props.length).length,
  'props total', result.reduce((s, c) => s + c.props.length, 0));
