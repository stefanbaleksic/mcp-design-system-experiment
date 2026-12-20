#!/usr/bin/env python3
"""Progress of the main runs: runs/progress.html (refreshes itself every 60 s) and runs/progress.json. Reads only run.json files.
usage: progress.py [--loop 60]"""
import glob, json, os, statistics, sys, time
from datetime import datetime, timezone, timedelta
ROOT = os.path.expanduser('~/design-systems-t2/mcp-experiment'); RUNS = os.path.join(ROOT, 'runs')
NAMES = {'claude': 'A1 Claude Code (Sonnet 5.5)', 'codex': 'A2 Codex CLI (gpt-6.2-sol)', 'opencode': 'A3 opencode + qwen4 (stopped, 36 runs)', 'opencode-a4': 'A4 opencode + gemma4:26b (addendum v1.1)', 'opencode-a5': 'A5 opencode + inkling-2-mini (addendum v1.2, draft)'}
COL = {'claude': '#2A9D90', 'codex': '#274754', 'opencode': '#E76E50', 'opencode-a4': '#A1A1AA', 'opencode-a5': '#8F66FF'}
TOTAL = {'claude': 432, 'codex': 432, 'opencode': 36, 'opencode-a4': 144, 'opencode-a5': 144}   # A3 stopped at 36 (DEVIATIONS 19 Dec 2026)


def collect():
    out = {}
    for ag in NAMES:
        recs = []
        for f in glob.glob(os.path.join(RUNS, f'S-*__{ag}__*.run.json')):
            try:
                recs.append(json.load(open(f)))
            except ValueError:
                pass
        done = [r for r in recs if not r.get('usage_limit_hit')]
        keys = {(r['task_id'], r['condition'], r['rep']) for r in done}
        secs = [r['agent_seconds'] for r in done if isinstance(r.get('agent_seconds'), (int, float))]
        ends = sorted(r['ended'] for r in done if r.get('ended'))
        rate = None
        if len(ends) >= 5:
            t0 = datetime.fromisoformat(ends[max(0, len(ends) - 30)]); t1 = datetime.fromisoformat(ends[-1])
            n = min(30, len(ends)) - 1; rate = (t1 - t0).total_seconds() / n if n and t1 > t0 else None
        left = max(0, TOTAL[ag] - len(keys))
        out[ag] = {'done': len(keys), 'total': TOTAL[ag], 'limit_hits': len(recs) - len(done),
                   'timeouts': sum(r.get('agent_exit') == 'timeout' for r in done), 'build_ok': sum(bool(r.get('build_ok')) for r in done),
                   'median_s': round(statistics.median(secs), 1) if secs else None,
                   'eta': (datetime.now(timezone.utc) + timedelta(seconds=rate * left)).astimezone().strftime('%d.%m. %H:%M') if rate and left else ('done' if not left else '—'),
                   'last': ends[-1][11:16] + ' UTC' if ends else '—'}
    # pilots of the addendum agents (P-* runs, 10 each) and their result files
    out['_pilots'] = {}
    for ag, res in (('opencode-a4', 'A4_PILOT.json'), ('opencode-a5', 'A5_PILOT.json')):
        n = len(glob.glob(os.path.join(RUNS, f'P-*__{ag}__*.run.json')))
        rp = os.path.join(RUNS, res)
        out['_pilots'][ag] = {'runs': min(n, 10), 'result': json.load(open(rp)) if os.path.exists(rp) else None}
    # A2 stopped at the weekly usage limit (codex_limit_watch.py); no estimated end while it waits
    cs = os.path.join(RUNS, 'CODEX_LIMIT_STOP.json')
    if os.path.exists(cs) and out['codex']['done'] < TOTAL['codex']:
        out['codex']['eta'] = 'stopped at the usage limit, waits for the reset'
    stop = os.path.join(RUNS, 'A3_STOP_RULE.json')
    out['_a3_rule'] = json.load(open(stop)) if os.path.exists(stop) else None
    out['_updated'] = datetime.now().strftime('%d.%m.%Y %H:%M:%S')
    return out


def page(d):
    bars = ''
    for ag, name in NAMES.items():
        x = d[ag]; p = 100 * x['done'] / x['total']
        bars += f'''<div class=card><div class=h><b>{name}</b><span>{x['done']} / {x['total']} ({p:.1f}%)</span></div>
<div class=track><div class=fill style="width:{p:.2f}%;background:{COL[ag]}"></div></div>
<div class=m>build ok {x['build_ok']} · time-outs {x['timeouts']} · usage-limit retries {x['limit_hits']} · median {x['median_s']} s ·
last run {x['last']} · estimated end {x['eta']}</div></div>'''
    a3 = d['_a3_rule']; a3t = ('A3 stop rule: not evaluated yet (after the first 36 A3 runs)' if not a3 else
                              f"A3 stop rule: {a3['timeouts']}/{a3['runs']} time-outs, {a3['mcp_runs_over_25_calls']}/{a3['mcp_runs']} MCP runs over 25 calls → {'STOP' if a3['stop'] else 'continue'}")
    pil = ''
    for ag, x in d['_pilots'].items():
        r = x['result']
        if r is None and x['runs'] == 0:
            continue
        st = ('running' if r is None else ('passed' if r['pass'] else 'not passed') +
              f" · {r['timeouts']} time-outs · median {r['median_seconds']} s · MCP calls {r['mcp_calls']}")
        pil += f'''<div class=card><div class=h><b>Pilot {NAMES[ag].split(' (')[0]}</b><span>{x['runs']} / 10</span></div>
<div class=track><div class=fill style="width:{10 * x['runs']}%;background:{COL[ag]}"></div></div><div class=m>{st}</div></div>'''
    pil = f'<h3>Pilots of the addendum agents</h3>{pil}' if pil else ''
    return f'''<!DOCTYPE html><html><head><meta charset=utf-8><meta http-equiv=refresh content=60><title>MCP runs</title><style>
body{{font:14px -apple-system,Helvetica,sans-serif;max-width:760px;margin:32px auto;color:#18181B}} .card{{margin:18px 0}}
.h{{display:flex;justify-content:space-between;margin-bottom:6px}} .track{{height:18px;background:#F4F4F5;border-radius:9px;overflow:hidden}}
.fill{{height:100%;border-radius:9px}} .m{{color:#71717A;font-size:12px;margin-top:5px}}</style></head><body>
<h2>Main runs of the MCP experiment</h2>{bars}<p class=m>{a3t}</p>{pil}<p class=m>Updated {d['_updated']} · this page reloads every minute</p></body></html>'''


def once():
    d = collect()
    json.dump(d, open(os.path.join(RUNS, 'progress.json'), 'w'), indent=1)
    open(os.path.join(RUNS, 'progress.html'), 'w').write(page(d))
    return d


if __name__ == '__main__':
    if len(sys.argv) > 2 and sys.argv[1] == '--loop':
        while True:
            once(); time.sleep(int(sys.argv[2]))
    else:
        print(json.dumps({k: v for k, v in once().items() if not k.startswith('_')}, indent=1))
