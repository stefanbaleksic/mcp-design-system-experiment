# Deviations from protocol v1.0

Each change after the freeze (tag `protocol-v1.0`) is recorded here before the affected runs, with the date and the reason (protocol 7).

| Date | Protocol section | Change | Reason | Commit |
|---|---|---|---|---|
| 2026-12-18 | 2.0, 5.3, 6 | Analysis code only, after the tag and before any analysis: `postprocess.py` also writes the element table (`results/main_runs_elements.csv`, one row per JSX element with the design factors of its run); `ds-mcp/mcp_paper_analysis.R` added: it implements 5.2 to 6.3 as written (primary model, H1, H2, sensitivity, manipulation check, LPIPS, axe-core, element model, cost) and the figures; tested on simulated data. | The frozen protocol names these analyses; the code that runs them was not complete at the tag. No run, task, measure or outcome definition changes. | this commit |

## 2026-12-19 06:40 CET: interruption of the main runs (no change of method)
- What: at about 01:00 CET on 19 Dec 2026 the harness process and the progress page stopped. The Mac did not sleep or restart (uptime 20 days); the desktop app that had started the processes restarted at that time and ended its child processes.
- Effect: two runs were cut off in progress (S-C-07 carbon mcp codex r3, S-C-02 carbon mcp opencode r3). They have no run.json, are moved to runs/_interrupted/ and are not analysed. `main_run.py` runs them again from the start with a new run id, in the same random order (seed 42). No completed run is changed.
- Change: none in the protocol, the tasks or the code. The harness is started again in its own process session, so a restart of the desktop app does not stop it.
- Gap: about 5.5 hours with no runs (01:00 to 06:40 CET). Codex and qwen4 runs were not affected otherwise; Claude runs were complete before the interruption.

## 2026-12-19 07:28 CET: agent A3 stopped by the pre-specified rule (protocol 3.1)
- Rule (set before the freeze): stop A3 if, in its first 36 main runs, more than 20% reach the time limit, or more than 20% of its MCP runs make more than 25 MCP calls.
- Result, computed by `main_run.py` and saved in `runs/A3_STOP_RULE.json`: 9 of 36 runs reached the 900 s limit (25.0%); 3 of 14 MCP runs made more than 25 calls (21.4%). Both criteria are above the threshold.
- Action: A3 (opencode 2.3.0 with qwen4:35b-a3b) stops after 36 runs. The 36 runs are kept and reported descriptively. The confirmatory analyses use agents A1 and A2 only; the paper reports the stop of A3 as a limitation. qwen4 stays A3; no other model replaces it.
- No other change. A1 and A2 continue as planned.
