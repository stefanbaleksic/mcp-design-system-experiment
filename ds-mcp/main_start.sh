#!/bin/zsh
# Start the main runs for a long period (night, days): no sleep of the Mac, output to runs/main_run.out.
# usage: zsh ds-mcp/main_start.sh [--agents claude,codex,opencode]
# Stop: touch runs/STOP (each agent stops after its current run). Check: tail -f runs/main_run.log
set -e
cd ~/design-systems-t2/mcp-experiment
zsh ds-mcp/preflight_main.sh || { echo "preflight failed: no start"; exit 1; }
rm -f runs/STOP
nohup caffeinate -dimsu python3 ds-mcp/main_run.py "$@" >> runs/main_run.out 2>&1 &
echo "started, PID $!; log: runs/main_run.log"
