#!/usr/bin/env node
// Design-system MCP server for the INFOTEH 2027 design-to-code experiment.
// One server, one design system per process: node server.mjs carbon | hds
// All content comes from data/<system>.json, built only from the pinned npm packages
// (types and shipped CSS). Nothing comes from Storybook stories: they are the experiment's tasks.
// Every tool call is appended to the log file in $DS_MCP_LOG (one JSON line), for the manipulation check.
import { McpServer } from '@modelcontextprotocol/sdk/server/mcp.js';
import { StdioServerTransport } from '@modelcontextprotocol/sdk/server/stdio.js';
import { LATEST_PROTOCOL_VERSION, SUPPORTED_PROTOCOL_VERSIONS } from '@modelcontextprotocol/sdk/types.js';
import { z } from 'zod';
import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';

const HERE = path.dirname(fileURLToPath(import.meta.url));
const system = process.argv[2];
if (!['carbon', 'hds'].includes(system)) {
  console.error('usage: server.mjs carbon|hds [log-file]');
  process.exit(2);
}
const data = JSON.parse(fs.readFileSync(path.join(HERE, 'data', `${system}.json`), 'utf8'));
const LABEL = system === 'carbon' ? 'Carbon Design System (@carbon/react)' : 'Helsinki Design System (hds-react)';
const byName = new Map(data.components.map((c) => [c.name.toLowerCase(), c]));

const LOG_FILE = process.env.DS_MCP_LOG || process.argv[3] || null;   // env, or the second argument (some agents drop env)
function log(tool, args, found) {
  const f = LOG_FILE;
  if (!f) return;
  try {
    fs.appendFileSync(f, JSON.stringify({ t: new Date().toISOString(), system, tool, args, found }) + '\n');
  } catch { /* logging must never break a tool call */ }
}
const text = (s) => ({ content: [{ type: 'text', text: s }] });
const firstLine = (s) => (s || '').split('\n')[0].slice(0, 160);

function findComponent(name) {
  const c = byName.get(String(name).toLowerCase());
  if (c) return { c, suggestions: [] };
  const q = String(name).toLowerCase();
  const lev = (a, b) => {
    const d = Array.from({ length: a.length + 1 }, (_, i) => [i, ...Array(b.length).fill(0)]);
    for (let j = 1; j <= b.length; j++) d[0][j] = j;
    for (let i = 1; i <= a.length; i++) for (let j = 1; j <= b.length; j++)
      d[i][j] = Math.min(d[i - 1][j] + 1, d[i][j - 1] + 1, d[i - 1][j - 1] + (a[i - 1] === b[j - 1] ? 0 : 1));
    return d[a.length][b.length];
  };
  const suggestions = data.components
    .filter((x) => x.kind !== 'icon')
    .map((x) => ({ n: x.name, s: x.name.toLowerCase().includes(q) ? 0 : lev(q, x.name.toLowerCase()) }))
    .filter((x) => x.s <= 2).sort((a, b) => a.s - b.s).slice(0, 10).map((x) => x.n);
  return { c: null, suggestions };
}

const RO = { readOnlyHint: true, destructiveHint: false, idempotentHint: true, openWorldHint: false };
const server = new McpServer({ name: `ds-${system}`, version: '0.1.2' });

server.registerTool('list_components', {
  title: 'List components',
  annotations: RO,
  description: `List the React components of the ${LABEL}, version ${data.version}. ` +
    `Import them from '${data.import_from}'. Use this first to find which components exist.`,
  inputSchema: {
    kind: z.enum(['component', 'compound', 'icon', 'context', 'all']).optional()
      .describe("component (default, includes compound sub-components such as Dialog.Header), icon, context, or all"),
    query: z.string().optional().describe('Optional text to filter component names, for example "modal" or "table"'),
  },
}, async ({ kind = 'component', query }) => {
  const kinds = kind === 'all' ? null : kind === 'component' ? ['component', 'compound'] : [kind];
  let list = data.components.filter((c) => !kinds || kinds.includes(c.kind));
  if (query) list = list.filter((c) => c.name.toLowerCase().includes(query.toLowerCase()));
  log('list_components', { kind, query }, list.length);
  const lines = list.map((c) => `- ${c.name}${c.deprecated ? ' (deprecated)' : ''}${c.description ? ': ' + firstLine(c.description) : ''}`);
  return text(`${LABEL} ${data.version}. Import from '${data.import_from}'.\n${list.length} items:\n${lines.join('\n')}`);
});

server.registerTool('get_component_api', {
  title: 'Get component API',
  annotations: RO,
  description: `Get the props of one ${LABEL} component: name, type, required, default and description. ` +
    'Inherited HTML attributes are not listed, only counted.',
  inputSchema: { name: z.string().describe('Component name exactly as list_components gives it, for example "Button" or "Dialog.Header"') },
}, async ({ name }) => {
  const { c, suggestions } = findComponent(name);
  log('get_component_api', { name }, Boolean(c));
  if (!c) return text(`No component "${name}" in ${LABEL}.${suggestions.length ? ' Did you mean: ' + suggestions.join(', ') + '?' : ' Use list_components.'}`);
  const props = c.props.map((p) =>
    `- ${p.name}${p.required ? ' (required)' : ''}: ${p.type}` +
    `${p.default && p.default !== true ? ` = ${p.default}` : ''}${p.deprecated ? ' (deprecated)' : ''}` +
    `${p.description ? '\n    ' + p.description.replace(/\n/g, ' ') : ''}`);
  return text(`${c.name} (${c.kind}) from '${data.import_from}'${c.deprecated ? ' — deprecated' : ''}\n` +
    `${c.description ? c.description + '\n' : ''}` +
    `Props (${c.props.length} own; ${c.inherited_props_n} inherited HTML/React attributes not listed):\n${props.join('\n')}`);
});

server.registerTool('get_component_example', {
  title: 'Get component example',
  annotations: RO,
  description: `Get a minimal usage example of one ${LABEL} component: the import and the element with its required props.`,
  inputSchema: { name: z.string().describe('Component name, for example "Button" or "Dialog.Header"') },
}, async ({ name }) => {
  const { c, suggestions } = findComponent(name);
  log('get_component_example', { name }, Boolean(c && c.example));
  if (!c || !c.example) return text(`No example for "${name}".${suggestions.length ? ' Did you mean: ' + suggestions.join(', ') + '?' : ''}`);
  return text('```tsx\n' + c.example + '\n```');
});

server.registerTool('get_tokens', {
  title: 'Get design tokens',
  annotations: RO,
  description: `Get design tokens of the ${LABEL}: CSS custom properties (and, for Carbon, type styles) with their values. ` +
    'Use them in CSS instead of hard-coded colours, spacing and font sizes.',
  inputSchema: {
    group: z.enum(['color', 'spacing', 'typography', 'breakpoint', 'shadow', 'other', 'all']).optional().describe('Token group (default all)'),
    query: z.string().optional().describe('Optional text to filter token names, for example "text" or "border"'),
  },
}, async ({ group = 'all', query }) => {
  let list = data.tokens.filter((t) => group === 'all' || t.group === group);
  if (query) list = list.filter((t) => t.name.toLowerCase().includes(query.toLowerCase()));
  log('get_tokens', { group, query }, list.length);
  const notes = [...new Set(list.map((t) => t.note).filter(Boolean))];
  return text(`${list.length} tokens (${group}).${notes.length ? ' Note: ' + notes.join(' ') : ''}\n` +
    list.map((t) => `${t.name}: ${t.value}`).join('\n'));
});

// 0.1.2: log the initialize request (client name and version, requested and agreed protocol version) for the protocol record.
// The agreed version follows the SDK rule: the requested version if the SDK supports it, else the latest version of the SDK.
const transport = new StdioServerTransport();
await server.connect(transport);
const onmessage = transport.onmessage;
transport.onmessage = (msg, extra) => {
  if (msg && msg.method === 'initialize' && LOG_FILE) {
    const requested = msg.params?.protocolVersion ?? null;
    const agreed = SUPPORTED_PROTOCOL_VERSIONS.includes(requested) ? requested : LATEST_PROTOCOL_VERSION;
    try {
      fs.appendFileSync(LOG_FILE, JSON.stringify({ t: new Date().toISOString(), system, event: 'initialize',
        client: msg.params?.clientInfo ?? null, requested, agreed, server_version: '0.1.2' }) + '\n');
    } catch { /* logging must never break the session */ }
  }
  return onmessage?.(msg, extra);
};
