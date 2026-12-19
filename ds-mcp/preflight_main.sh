#!/bin/zsh
# Checks before the main runs (MCP experiment). Changes nothing. Exit code = number of failed checks. DRAFT 0.1, 18 Dec 2026 (Claude).
cd ~/design-systems-t2/mcp-experiment
fail=0
ok()  { print "ok    $1"; }
bad() { print "FAIL  $1"; fail=$((fail+1)); }
want() { [[ "$2" == *"$3"* ]] && ok "$1: $2" || bad "$1: '$2' (expected $3)"; }

want "claude version"   "$(claude --version 2>/dev/null | head -1)" "2.1.325"
want "codex version"    "$(codex --version 2>/dev/null | head -1)" "0.177.1"
want "opencode version" "$(opencode --version 2>/dev/null | head -1)" "2.3.0"
a3_stopped=$(python3 -c "import json;print(json.load(open('runs/A3_STOP_RULE.json'))['stop'])" 2>/dev/null)   # DEVIATIONS 19 Dec 2026
if [[ "$a3_stopped" != True ]]; then
want "ollama version"   "$(ollama --version 2>/dev/null | tail -1)" "0.40.24"
fi
claude auth status 2>/dev/null | grep -qi 'loggedIn.*true\|logged in' && ok "claude logged in" || bad "claude not logged in (claude auth login)"
codex login status 2>&1 | grep -qi 'logged in' && ok "codex logged in" || bad "codex not logged in (codex login)"
if [[ "$a3_stopped" != True ]]; then
lim=$(sysctl -n iogpu.wired_limit_mb 2>/dev/null)
(( lim >= 43008 )) && ok "GPU wired limit $lim MB" || bad "GPU wired limit $lim MB: run  sudo sysctl iogpu.wired_limit_mb=43008  (resets at each restart)"
dig=$(curl -s localhost:11434/api/tags | python3 -c "import sys,json;print(next((m['digest'] for m in json.load(sys.stdin)['models'] if m['name'].startswith('qwen4-35b-a3b-64k')),'none'))" 2>/dev/null)
[[ "$dig" == 2bc49ac25b16* ]] && ok "model digest ${dig[1,12]}" || bad "model digest '$dig' (expected 2bc49ac25b16…; is Ollama running?)"
else
print "note  A3 stopped (runs/A3_STOP_RULE.json): Ollama, GPU limit and A3 digest not checked"
fi
free=$(df -g ~ | awk 'NR==2{print $4}')
(( free >= 15 )) && ok "free disk ${free} GB" || bad "free disk ${free} GB (need 15 GB for 1,296 run folders and renders)"
n=$(awk -F, 'NR>1 && $1 ~ /^S-/ && $8=="True"' reference/carbon/refs.csv reference/hds/refs.csv | wc -l | tr -d ' ')
(( n == 72 )) && ok "72 main references rendered" || bad "main references rendered: $n (expected 72)"
[[ -x sim/.venv/bin/python ]] && ok "similarity environment" || bad "sim/.venv missing"
[[ -f runs/STOP ]] && print "note  runs/STOP exists (main_start.sh removes it)"
pmset -g | grep -q ' sleep.*0' && ok "system sleep off" || print "note  system sleep is on; main_start.sh uses caffeinate"
print "failed checks: $fail"
exit $fail
