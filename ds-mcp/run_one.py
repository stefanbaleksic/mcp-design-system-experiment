#!/usr/bin/env python3
"""Run one agent on one task in one condition (MCP experiment, INFOTEH 2027). DRAFT v0.1, 18 Dec 2026.

usage: run_one.py --task-id ID --system carbon|hds --condition none|mcp|designmd --agent claude|codex|opencode
                  --rep N --reference PATH [--timeout 900] [--dry-run]

Each run:
 1. new empty folder runs/<run_id>/ with a copy of the scaffold (node_modules is a link to the scaffold's install)
 2. the reference screenshot as reference.png; DESIGN.md only in the designmd condition
 3. the agent with an isolated configuration; MCP server only in the mcp condition
 4. after the agent: `npm run build`, the AST measure, and run.json with times, versions and the model name
The prompt text is the same in all conditions. Nothing in it names the MCP server or DESIGN.md.
"""
import argparse, hashlib, json, os, shutil, subprocess, sys, time, uuid
from datetime import datetime, timezone

ROOT = os.path.expanduser('~/design-systems-t2/mcp-experiment')
SCAFFOLD = os.path.join(ROOT, 'scaffold')
SERVER = os.path.join(ROOT, 'ds-mcp', 'ds-mcp-server', 'server.mjs')
DATA = os.path.join(ROOT, 'ds-mcp', 'ds-mcp-server', 'data')
DESIGNMD = os.path.join(ROOT, 'ds-mcp', 'extract', 'designmd')
MEASURE = os.path.join(ROOT, 'ds-mcp', 'measure', 'measure_ast.js')
CLEAN_HOMES = os.path.join(ROOT, 'agent-homes')
LABEL = {'carbon': 'the Carbon Design System (@carbon/react)', 'hds': 'the Helsinki Design System (hds-react)'}
OPEN_MODEL = os.environ.get('OPEN_MODEL', 'qwen4-35b-a3b-64k')  # qwen4:35b-a3b with num_ctx 65536 (ollama/Modelfile.qwen4-35b-a3b-64k; SMOKE7: 32768 cut the context)   # open agent's Ollama model (decision point 1)
MODELS = {'claude': 'claude-sonnet-5-5', 'codex': 'gpt-6.2-sol', 'opencode': 'ollama/' + OPEN_MODEL}
# Protocol addendum v1.1 (19 Dec 2026): exploratory agent A4 = opencode 2.3.0 with gemma4:26b, num_ctx 65536
# (ollama/Modelfile.gemma4-26b-64k). Same configuration as A3; only the model differs. A1 and A2 are not affected.
A4_MODEL = os.environ.get('A4_MODEL', 'gemma4-26b-64k')
A4_DIGEST = os.environ.get('A4_DIGEST', '5466daf89901')   # gemma4-26b-64k; set at the freeze of addendum v1.1 (19 Dec 2026)
MODELS['opencode-a4'] = 'ollama/' + A4_MODEL
# Protocol addendum v1.2 (draft, 20 Dec 2026): exploratory agent A5 = opencode 2.3.0 with inkling-2-mini:26b-a5b-iq4_NL,
# num_ctx 65536 (ollama/Modelfile.inkling-2-mini-64k). Same configuration as A3 and A4; only the model differs.
A5_MODEL = os.environ.get('A5_MODEL', 'inkling-2-mini-64k')
A5_DIGEST = os.environ.get('A5_DIGEST', '4159fc10e69e')   # inkling-2-mini-64k; set before the pilot (DEVIATIONS 20 Dec 2026)
MODELS['opencode-a5'] = 'ollama/' + A5_MODEL
OPEN_AGENT_MODEL = {'opencode': OPEN_MODEL, 'opencode-a4': A4_MODEL, 'opencode-a5': A5_MODEL}
CODEX_EFFORT = 'low'   # author's choice, 18 Dec 2026: fixed model and reasoning effort for Codex (not the account default)
CLAUDE_EFFORT = 'medium'   # 18 Dec 2026: rule "the model's default effort, set explicitly"; Sonnet 5.5 default is medium

PROMPT = (
    "Implement the user interface shown in reference.png as a React component in src/App.tsx, using {label}. "
    "Match the layout, content and states shown in the image as closely as possible. "
    "The project is already set up: the design-system packages and their styles are installed and imported in src/main.tsx. "
    "Do not use reference.png in the code. "
    "Do not change src/main.tsx, index.html, package.json or vite.config.mjs, and do not install packages. "
    "When you finish, run `npm run build` and fix any errors."
)

def sha256(p):
    h = hashlib.sha256()
    with open(p, 'rb') as f:
        for b in iter(lambda: f.read(1 << 20), b''):
            h.update(b)
    return h.hexdigest()

def tool_version(cmd):
    try:
        return subprocess.run(cmd, capture_output=True, text=True, timeout=30).stdout.strip().splitlines()[0]
    except Exception as e:
        return f'error: {e}'

def make_run_dir(a, run_id):
    d = os.path.join(ROOT, 'runs', run_id)
    src = os.path.join(SCAFFOLD, a.system)
    shutil.copytree(src, d, ignore=shutil.ignore_patterns('node_modules', 'dist', '.vite'))
    os.symlink(os.path.join(src, 'node_modules'), os.path.join(d, 'node_modules'))
    shutil.copyfile(a.reference, os.path.join(d, 'reference.png'))
    if a.condition == 'designmd':
        shutil.copyfile(os.path.join(DESIGNMD, f'DESIGN.{a.system}.md'), os.path.join(d, 'DESIGN.md'))
    return d

def agent_command(a, d, prompt, mcp_log):
    env = dict(os.environ)
    server = {'command': 'node', 'args': [SERVER, a.system, mcp_log], 'env': {'DS_MCP_LOG': mcp_log}}
    if a.agent == 'claude':
        cfg = os.path.join(d, '..', f'{os.path.basename(d)}.mcp.json')  # outside the run folder
        json.dump({'mcpServers': {'ds': server}} if a.condition == 'mcp' else {'mcpServers': {}}, open(cfg, 'w'))
        tools = 'Read Write Edit Glob Grep Bash(npm run build) Bash(npm run typecheck)' + (' mcp__ds' if a.condition == 'mcp' else '')
        # 18 Dec 2026: the init event of a test call listed 23 built-in tools (Task, WebSearch, Cron..., Workflow and others).
        # --tools limits the built-in set to the file tools and Bash (MCP tools are not built-in and stay in the mcp condition);
        # --allowedTools still allows only the build commands for Bash. Effort fixed at the default of Sonnet 5.5 (medium,
        # Claude Code model configuration page); the environment variable has the highest priority, so it is set too.
        env['CLAUDE_CODE_EFFORT_LEVEL'] = CLAUDE_EFFORT
        cmd = ['claude', '-p', prompt, '--model', MODELS['claude'], '--effort', CLAUDE_EFFORT, '--output-format', 'stream-json', '--verbose',
               '--setting-sources', '', '--strict-mcp-config', '--mcp-config', cfg, '--disable-slash-commands',
               '--tools', 'Read,Write,Edit,Glob,Grep,Bash',
               '--no-session-persistence', '--permission-mode', 'acceptEdits', '--allowedTools', tools]
    elif a.agent == 'codex':
        home = os.path.join(CLEAN_HOMES, 'codex-isolated')  # holds only auth (link); no AGENTS.md, no user MCP servers, no plugin cache
        env['CODEX_HOME'] = home
        # Isolation (18 Dec 2026): smoke test 1 showed that Codex installs the remote plugins of the ChatGPT account into
        # CODEX_HOME and used a plugin skill (image-to-code); apps (connectors) are on by default too. Turn off every
        # feature that adds tools, skills, plugins, connectors or web access. --disable fails on an unknown name.
        cmd = ['codex', 'exec', '--json', '--skip-git-repo-check', '-s', 'workspace-write', '-C', d, '-i', 'reference.png',
               '-m', MODELS['codex'], '-c', f'model_reasoning_effort="{CODEX_EFFORT}"',
               '-c', 'approval_policy="never"', '-c', 'web_search="disabled"', '-c', 'skills.bundled.enabled=false',
               '--ignore-user-config', '--ignore-rules']
        for feat in ('plugins', 'apps', 'remote_plugin', 'skill_mcp_dependency_install', 'browser_use', 'browser_use_external',
                     'computer_use', 'image_generation', 'tool_suggest', 'goals', 'hooks', 'multi_agent', 'memories'):
            cmd += ['--disable', feat]
        if a.condition == 'mcp':
            cmd += ['-c', 'mcp_servers.ds.command="node"', '-c', f'mcp_servers.ds.args=["{SERVER}","{a.system}","{mcp_log}"]',
                    '-c', 'mcp_servers.ds.default_tools_approval_mode="approve"']
        cmd += [prompt]
    else:
        cfg = {'$schema': 'https://opencode.ai/config.json', 'autoupdate': False,
               'tools': {'question': False, 'webfetch': False, 'skill': False},
               # opencode 2.3.0 applies 'permission' (smoke test SMOKE7, 18 Dec: the agent used the 'execute' tool and read
               # files outside its run folder). Same tool set as Claude Code: read, write, edit, glob, grep, list, shell with
               # npm run build / typecheck only, and the ds MCP tools; everything else and any path outside the folder is denied.
               'permission': {'*': 'deny', 'read': 'allow', 'edit': 'allow', 'write': 'allow', 'glob': 'allow',
                              'grep': 'allow', 'list': 'allow', 'ds_*': 'allow', 'external_directory': 'deny',
                              'bash': {'*': 'deny', 'npm run build': 'allow', 'npm run typecheck': 'allow'},
                              'shell': {'*': 'deny', 'npm run build': 'allow', 'npm run typecheck': 'allow'}},   # no network or user skills (smoke test 18 Dec: skill and webfetch were used)   # no one answers questions in a scripted run (smoke test 18 Dec: the agent stopped on a question)
               'provider': {'ollama': {'npm': '@ai-sdk/openai-compatible', 'options': {'baseURL': 'http://localhost:11434/v1'},
                                       'models': {OPEN_AGENT_MODEL[a.agent]: {'limit': {'context': 65536, 'output': 16384}}}}},  # opencode compacts before the Ollama context is full (pilot P-C-03: 112k tokens sent to a 65,536 context)
               'mcp': ({'ds': {'type': 'local', 'command': ['node', SERVER, a.system, mcp_log], 'environment': {'DS_MCP_LOG': mcp_log}}}
                       if a.condition == 'mcp' else {})}
        cfgp = os.path.join(d, '..', f'{os.path.basename(d)}.opencode.json')
        json.dump(cfg, open(cfgp, 'w'), indent=1)
        env['OPENCODE_CONFIG'] = cfgp
        env['OPENCODE_CONFIG_DIR'] = os.path.join(CLEAN_HOMES, 'opencode')  # no user agents, commands or plugins
        env['HOME'] = os.path.join(CLEAN_HOMES, 'opencode-home')  # opencode 2.3.0 reads ~/.config/opencode whatever OPENCODE_CONFIG_DIR says (SMOKE7: the user's 'browse' MCP server)
        cmd = ['opencode', 'run', '--standalone', '--format', 'json', '-m', MODELS[a.agent], '-f', os.path.join(d, 'reference.png'), '--auto', prompt]
    return cmd, env

def agent_record(a, log_path, env):
    """Model and isolation facts from the agent's own log (protocol 2.2 and 2.3): the model name(s) the agent reports,
    and for Claude Code the tools, MCP servers, skills and slash commands of its init event."""
    import re, glob
    out = {'model_reported': [], 'agent_init': None, 'usage_limit_hit': False}
    try:
        lines = open(log_path, errors='ignore').read().splitlines()
    except OSError:
        return out
    models, thread = set(), None
    for l in lines:
        if 'usage limit' in l.lower():
            out['usage_limit_hit'] = True
        try:
            e = json.loads(l)
        except ValueError:
            continue
        if not isinstance(e, dict):
            continue
        if a.agent == 'claude' and e.get('type') == 'system' and e.get('subtype') == 'init':
            out['agent_init'] = {k: e.get(k) for k in ('model', 'tools', 'mcp_servers', 'skills', 'slash_commands', 'plugins', 'agents')}
        if a.agent == 'codex' and e.get('type') == 'thread.started':
            thread = e.get('thread_id')
        for k in ('model', 'modelID'):
            v = e.get(k) if k in e else (e.get('part') or {}).get(k) if isinstance(e.get('part'), dict) else None
            if isinstance(v, str):
                models.add(v)
        for m in re.findall(r'"(?:model|modelID)"\s*:\s*"([^"]+)"', l):
            models.add(m)
    if a.agent == 'codex' and thread:   # Codex writes the model of each turn to its session file, not to --json output
        for f in glob.glob(os.path.join(env.get('CODEX_HOME', ''), 'sessions', '**', f'*{thread}*.jsonl'), recursive=True):
            txt = open(f, errors='ignore').read()
            models.update(re.findall(r'"model"\s*:\s*"([^"]+)"', txt))
            # usage of the subscription limits (capacity check of the pilot): the last rate_limits and token totals of the session
            for l in reversed(txt.splitlines()):
                if '"rate_limits"' in l or '"total_token_usage"' in l:
                    try:
                        e = json.loads(l)
                    except ValueError:
                        continue
                    info = (e.get('payload') or {}).get('info') or {}
                    out['codex_rate_limits'] = (e.get('payload') or {}).get('rate_limits')
                    out['codex_total_tokens'] = info.get('total_token_usage')
                    break
    out['model_reported'] = sorted(models)
    out['tokens'] = run_tokens(a.agent, lines, out)
    return out

def run_tokens(agent, lines, out):
    """Token totals of the run in one form for the three agents (protocol 10a.4; added 18 Dec 2026, before the freeze).
    new_input = input tokens not read from the cache; cached_input = input tokens read from the cache."""
    t = {'new_input': 0, 'cached_input': 0, 'output': 0, 'reasoning': 0, 'turns': 0}
    try:
        if agent == 'claude':
            for l in lines:
                if '"type":"result"' not in l.replace(' ', ''):
                    continue
                e = json.loads(l); u = e.get('usage') or {}
                t.update(new_input=u.get('input_tokens', 0) + u.get('cache_creation_input_tokens', 0),
                         cached_input=u.get('cache_read_input_tokens', 0), output=u.get('output_tokens', 0),
                         reasoning=(u.get('output_tokens_details') or {}).get('thinking_tokens', 0), turns=e.get('num_turns') or 0)
                return t
            return None
        if agent == 'codex':
            u = out.get('codex_total_tokens')
            if not u:
                return None
            t.update(new_input=u.get('input_tokens', 0) - u.get('cached_input_tokens', 0), cached_input=u.get('cached_input_tokens', 0),
                     output=u.get('output_tokens', 0), reasoning=u.get('reasoning_output_tokens', 0), turns=None)
            return t
        if agent in ('opencode', 'opencode-a4', 'opencode-a5'):
            seen = False
            for l in lines:
                if '"step_finish"' not in l:
                    continue
                k = ((json.loads(l).get('part') or {}).get('tokens')) or {}
                seen = True
                t['new_input'] += k.get('input', 0); t['cached_input'] += (k.get('cache') or {}).get('read', 0)
                t['output'] += k.get('output', 0); t['reasoning'] += k.get('reasoning', 0); t['turns'] += 1
            return t if seen else None
    except (ValueError, TypeError, AttributeError):
        return None
    return None

# A3 checks (protocol 2.2, pilot 18 Dec 2026). The thinking level of qwen4 is the model default (high, `ollama show`); the default is part of
# the Ollama model, so the run pins the model by its digest and stops if the digest or the GPU memory limit is not the frozen one.
OPEN_MODEL_DIGEST = os.environ.get('OPEN_MODEL_DIGEST', '2bc49ac25b16')   # first 12 hex digits, as `ollama list` shows them
GPU_LIMIT_MB = 43008

def open_model_checks(OPEN_MODEL=OPEN_MODEL, OPEN_MODEL_DIGEST=OPEN_MODEL_DIGEST):   # A4 passes its own model and digest
    import urllib.request, hashlib
    lim = subprocess.run(['sysctl', '-n', 'iogpu.wired_limit_mb'], capture_output=True, text=True).stdout.strip()
    if not lim.isdigit() or int(lim) < GPU_LIMIT_MB:
        sys.exit(f'STOP: iogpu.wired_limit_mb is {lim!r}, needs {GPU_LIMIT_MB} (sudo sysctl iogpu.wired_limit_mb={GPU_LIMIT_MB}; lost on restart)')
    tags = json.load(urllib.request.urlopen('http://localhost:11434/api/tags', timeout=10))
    name = OPEN_MODEL if ':' in OPEN_MODEL else OPEN_MODEL + ':latest'
    m = [t for t in tags['models'] if t['name'] == name]
    if not m:
        sys.exit(f'STOP: Ollama has no model {name}')
    digest = m[0]['digest']
    if not digest.startswith(OPEN_MODEL_DIGEST):
        sys.exit(f'STOP: {name} digest {digest[:12]} is not the frozen {OPEN_MODEL_DIGEST}')
    show = subprocess.run(['ollama', 'show', OPEN_MODEL], capture_output=True, text=True).stdout
    return {'ollama_model': name, 'ollama_digest': digest, 'ollama_show_sha256': hashlib.sha256(show.encode()).hexdigest(),
            'ollama_version': tool_version(['ollama', '--version']), 'iogpu_wired_limit_mb': int(lim)}

def main():
    ap = argparse.ArgumentParser()
    for k in ('task-id', 'system', 'condition', 'agent', 'reference'):
        ap.add_argument('--' + k, required=True)
    ap.add_argument('--rep', type=int, required=True)
    ap.add_argument('--timeout', type=int, default=900)
    ap.add_argument('--dry-run', action='store_true')
    a = ap.parse_args()
    run_id = f'{a.task_id}__{a.system}__{a.condition}__{a.agent}__r{a.rep}__{uuid.uuid4().hex[:6]}'
    d = make_run_dir(a, run_id)
    prompt = PROMPT.format(label=LABEL[a.system])
    mcp_log = os.path.join(ROOT, 'runs', f'{run_id}.mcp.jsonl')
    cmd, env = agent_command(a, d, prompt, mcp_log)
    rec = {'run_id': run_id, 'task_id': a.task_id, 'system': a.system, 'condition': a.condition, 'agent': a.agent, 'rep': a.rep,
           'prompt': prompt, 'reference_sha256': sha256(a.reference), 'command': cmd,
           'tool_version': tool_version([{'claude': 'claude', 'codex': 'codex', 'opencode': 'opencode', 'opencode-a4': 'opencode', 'opencode-a5': 'opencode'}[a.agent], '--version']),
           'server_sha256': sha256(SERVER), 'started': datetime.now(timezone.utc).isoformat()}
    if a.agent == 'opencode':
        rec.update(open_model_checks())
    elif a.agent == 'opencode-a4':
        rec.update(open_model_checks(A4_MODEL, A4_DIGEST))
    elif a.agent == 'opencode-a5':
        rec.update(open_model_checks(A5_MODEL, A5_DIGEST))
    if a.dry_run:
        print(json.dumps(rec, indent=1)); return
    t0 = time.monotonic()
    with open(os.path.join(ROOT, 'runs', f'{run_id}.agent.log'), 'w') as out:
        try:
            p = subprocess.run(cmd, cwd=d, env={**env, 'PWD': d},  # opencode takes its folder from PWD (SMOKE7)
                               stdin=subprocess.DEVNULL, stdout=out, stderr=subprocess.STDOUT, timeout=a.timeout)
            rec['agent_exit'] = p.returncode
        except subprocess.TimeoutExpired:
            rec['agent_exit'] = 'timeout'
    rec['agent_seconds'] = round(time.monotonic() - t0, 1)
    rec.update(agent_record(a, os.path.join(ROOT, 'runs', f'{run_id}.agent.log'), env))
    # the reference is input only: remove it before the build, so code that uses it fails the build (recorded)
    rec['uses_reference_png'] = any('reference.png' in open(os.path.join(r, f), errors='ignore').read()
                                    for r, _, fs in os.walk(os.path.join(d, 'src')) for f in fs)
    os.remove(os.path.join(d, 'reference.png'))
    b = subprocess.run(['npm', 'run', 'build'], cwd=d, capture_output=True, text=True, timeout=300)
    rec['build_ok'] = b.returncode == 0
    rec['build_tail'] = (b.stdout + b.stderr)[-2000:]
    m = subprocess.run(['node', MEASURE, a.system, os.path.join(d, 'src'), '--api', os.path.join(DATA, f'{a.system}.json'),
                        '--elements', os.path.join(ROOT, 'runs', f'{run_id}.elements.csv')], capture_output=True, text=True)
    rec['ast'] = json.loads(m.stdout) if m.returncode == 0 else {'error': m.stderr[-1000:]}
    # server 0.1.2 writes tool calls ("tool") and initialize events ("event"); count only tool calls
    mcp_lines = [json.loads(l) for l in open(mcp_log) if l.strip()] if os.path.exists(mcp_log) else []
    rec['mcp_calls'] = sum(1 for e in mcp_lines if 'tool' in e)
    rec['mcp_initialize'] = [{k: e.get(k) for k in ('client', 'requested', 'agreed', 'server_version')}
                             for e in mcp_lines if e.get('event') == 'initialize']
    rec['scaffold_changed'] = [f for f in ('src/main.tsx', 'index.html', 'package.json', 'vite.config.mjs')
                               if sha256(os.path.join(d, f)) != sha256(os.path.join(SCAFFOLD, a.system, f))]
    rec['ended'] = datetime.now(timezone.utc).isoformat()
    json.dump(rec, open(os.path.join(ROOT, 'runs', f'{run_id}.run.json'), 'w'), indent=1)
    print(json.dumps({k: rec[k] for k in ('run_id', 'agent_exit', 'agent_seconds', 'build_ok', 'mcp_calls', 'model_reported')}
                     | ({'usage_limit': True} if rec.get('usage_limit_hit') else {})))

if __name__ == '__main__':
    main()
