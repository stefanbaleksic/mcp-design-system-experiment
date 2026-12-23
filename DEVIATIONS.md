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

## 2026-12-19 09:20 CET: qwen4 removed from the Mac; preflight skips the A3 checks after the A3 stop (no change of method)
- Reason: A3 stopped by the rule of protocol 3.1 (entry above), so no further A3 run is made. The author decided to free the disk space (about 35 GB) for the remaining runs; no backup copy of the weights is kept.
- Provenance kept in `ollama/qwen4-provenance/`: the Ollama tags with full digests, the output of `ollama show` and the Modelfile of both tags, and the Ollama manifests. The A3 runs stay identified by the digest (2bc49ac25b16…) as in protocol 2.2 and 8.
- Code change, made before the next start of the harness: `ds-mcp/preflight_main.sh` skips the checks of the Ollama version, the GPU memory limit and the A3 model digest when `runs/A3_STOP_RULE.json` says stop = true. No other check changes. `run_one.py` still refuses an A3 run if the model is missing, and `main_run.py` does not start the A3 worker after the stop.

## 2026-12-19 09:40 CET: harness additions for the exploratory agent A4 (protocol addendum v1.1, draft); A1 and A2 unchanged
- `ds-mcp/run_one.py`: new agent key `opencode-a4` (model `flint-1.1-64k`, digest set at the freeze of addendum v1.1). The change is additive. Check made before any A4 run: for one no-MCP and one MCP task, the Codex command that the changed script builds is identical to the command recorded in an earlier Codex run (run id parts ignored).
- `ds-mcp/a4_run.py` (new): A4 pilot and A4 main runs. `main_run.py` is not changed, so the order of the A1 and A2 runs does not change.
- `ds-mcp/progress.py`: the page shows A3 as 36 of 36 (stopped) and A4 as 0 of 144. It reads only run.json files.
- Dry runs of `run_one.py` made run folders with repeat 9 (outside the design); they are moved to `runs/_dryrun/` and are not analysed.

## 2026-12-19 09:25 CET: A4 pilot with flint-1.1 stopped; flint-1.1 cannot read images (addendum v1.1 draft 0.3)
- The first 5 A4 pilot runs with flint-1.1 (`flint-1.1-64k`, digest 6b1a105660e7) ended after 5 to 9 s with the Ollama error "Multimodal data provided, but model does not support multimodal requests" (HTTP 400). The pilot was stopped by hand during the sixth run (only the A4 pilot process was stopped; the A2 runs continued).
- The 6 run folders are moved to `runs/_a4_flint_invalid/` and are not analysed. `runs/main_index.csv` keeps their 5 lines.
- Addendum v1.1 draft 0.3 adds criterion 7 (image input) and names muse-glimmer:30b as the candidate. The addendum is not frozen yet; no A4 main run exists.

## 2026-12-19 09:35 CET: A4 model set to muse-glimmer:30b (addendum v1.1 draft 0.4)
- At the author's decision, the model without image input that was tried first is removed from the Mac and from the addendum text. The record of that attempt stays in this file (entries above) and in `runs/_a4_flint_invalid/`.
- `run_one.py`, `a4_run.py` and `progress.py` now name muse-glimmer (`muse-glimmer-64k`, Modelfile `ollama/Modelfile.muse-glimmer-64k`, num_ctx 65536). The A1 and A2 commands do not change.

## 2026-12-19 15:10 CET: A4 pilot with muse-glimmer:30b not passed (addendum v1.1 section 5)
- 10 pilot runs (`muse-glimmer-64k`, digest 702d2d4f9501), result in `pilot-a4/A4_PILOT_muse-glimmer.json` (copy of `runs/A4_PILOT.json`): 3 of 10 runs reached the 900 s limit (criterion: at most 1); median agent time 746.7 s (criterion: at most 600 s); all runs gave parsable code and built; the 5 MCP runs made 16, 7, 11, 3 and 10 MCP calls (criterion met).
- Two criteria failed, so muse-glimmer is not A4. No A4 main run was made. The addendum stays a draft.
- The pilot was paused from 10:05 to 13:44 CET at the author's request; the run cut off at the pause is in `runs/_interrupted/` and was run again from the start.
- Next step decided by the author: the remaining candidates (gemma4, bonsai-2, inkling-2-mini) are not yet checked against the criteria.

## 2026-12-19 16:05 CET: next A4 candidate gemma4:26b (addendum v1.1 draft 0.5)
- At the author's decision: muse-glimmer removed from the Mac; its 10 pilot runs and pilot result moved to `runs/_a4_muse_pilot/` (copy of the result in `pilot-a4/`), so the new pilot starts from zero.
- gemma4:26b checked against the criteria of addendum section 2 (Apache 2.0; vision and tools; mixture of experts with 3.8B active parameters; 18 GB at Q4_K_M; released 2026 with stated agentic and coding benchmark results) and set as the next candidate. Same pilot and pass criteria (section 5).
- `run_one.py`, `a4_run.py`, `progress.py` name gemma4 (`gemma4-26b-64k`, num_ctx 65536). The A1 and A2 commands do not change.

## 2026-12-19 16:01 CET: A2 (Codex) runs started again (no change of method)
- The A2 runs were stopped by hand at 10:05 CET (before the author was offline) and started again at 16:01 CET. The first runs record `plan_type` = plus: the ChatGPT plan has not changed. A later change of plan will be recorded here with its date (protocol 3, capacity decision).

## 2026-12-19 16:10 CET: addendum v1.1 draft 0.6: all eligible open-weight candidates, all results reported
- At the author's decision, the rule "A4 is the first candidate that passes the pilot" is replaced by: every candidate that meets the criteria is piloted (gemma4:26b, then bonsai-2, then inkling-2-mini, after muse-glimmer), every pilot result is reported, and each candidate that passes gets its own 144 main runs, one model at a time.
- Written while the gemma4 pilot was running (started 16:00 CET) and before its result (`runs/A4_PILOT.json`) existed.

## 2026-12-19 16:25 CET: addendum v1.1 draft 0.7: added pre-specified secondary analyses of A1 and A2, and a second rater
- At the author's decision, section 8 of the addendum adds: invented components (8.1), use of the MCP server with a dose-response test (8.2), an equivalence reading of the H1 contrast at plus or minus 0.30 log odds (8.3), and a second rater for the check of the element classes (8.4; name to be set, placeholder JOHN DOE).
- Written before any analysis of the main runs by condition: `results/` holds only `pilot_runs.csv` and `smoke_postprocess.csv` (pilot runs). H1, H2 and the primary analysis do not change.
- 16:40 CET: `ds-mcp/mcp_paper_analysis.R` implements addendum section 8 (`invented_components`, `dose_response`, `used_server`, `equivalence_h1`, `secondary_all`, called from `run_all`). Tested on simulated data only; it recovered the simulated reduction of invented names. No real data was used.

## 2026-12-19 17:55 CET: A4 pilot with gemma4:26b passed; addendum v1.1 frozen
- 10 pilot runs (`gemma4-26b-64k`, digest 5466daf89901): 1 of 10 at the time limit, median 198.75 s, all code parsable, MCP calls 14, 8, 8, 7, 7. All pass criteria met (`pilot-a4/A4_PILOT_gemma4-26b.json`).
- gemma4:26b is A4. `run_one.py` pins digest 5466daf89901. The addendum is frozen as v1.1 (tag `protocol-v1.1`) before the first A4 main run.
- 18:05 CET: the Zenodo record of the v1.1 release (DOI 10.5281/zenodo.25423444) holds the files of tag `protocol-v1.1`, but its version field says "protocol-v1.0", because `.zenodo.json` at the tag still had that value. `.zenodo.json` is corrected for later releases; the version field of the record is corrected by hand on Zenodo (metadata only, same DOI and files).

## 2026-12-19 18:15 CET: criteria check of the next candidates (addendum v1.1 section 2b; result goes into addendum v1.2)
- bonsai-2 (Prism ML): NOT eligible. The Ollama library build has the architecture qwen35, and the model is a ternary build of a Qwen base model (Qwen3.8-27B), so it fails criterion 3 (model family different from Qwen). Not piloted.
- inkling-2-mini (Thinking Machines): Apache 2.0; image input; mixture of experts with 26B total parameters and about 3.4B (base) to 5.4B (effective, looped) active parameters; library tag 26b-a5b about 19 GB; needs Ollama 0.40.18 or later (installed 0.40.24). The tag "tools" on the official library page and a stated MCP or agentic-coding benchmark (criterion 5) are still to be checked on the model page before any pilot.
- Pilot of inkling-2-mini only after the 144 A4 main runs of gemma4 (one model at a time on the GPU).

## 2026-12-20 04:32 CET: A4 (gemma4:26b) main runs finished
- 144 of 144 runs. 5 runs ended at the 900 s time limit (a protocol outcome, not an error). Build passed in 143 of 144 runs. Of the 72 MCP runs, 1 made no call to the server and none made more than 25 calls.
- The stop rule (addendum v1.1 section 4) was evaluated after the first 36 runs: 2/36 at the time limit, 0/17 MCP runs over 25 calls, stop = false (`runs/A4_STOP_RULE.json`).

## 2026-12-20 10:04 CET: candidate A5 = inkling-2-mini (addendum v1.2, draft): criteria met, pilot starts
- Criteria of addendum section 2, checked on 20 Dec 2026: (1) Apache 2.0 (licence in `ollama show`); (2) capability "tools" on the official Ollama library page and in `ollama show`; (3) family Thinking Machines, not Qwen (architecture inkling2_loop); (4) library tag 26b-a5b-iq4_NL is 19 GB (4-bit, at most 25 GB); (5) released 20 Nov 2026, the lab reports MCP Atlas (public split) 82.7 %; (6) image input ("vision"). Order of preference: about 5.4B active parameters, so it is not a model with at most 3B active parameters; this is a preference, not a criterion.
- Author's decision (20 Dec 2026, 09:58 CET): download the model and run the pilot.
- Model: `inkling-2-mini:26b-a5b-iq4_NL` (digest 7a228e6f7e55), local model `inkling-2-mini-64k` (digest 4159fc10e69e) with num_ctx 65536, as for A3 and A4 (`pilot-a5/Modelfile.inkling-2-mini-64k`, `pilot-a5/show_inkling-2-mini-64k.txt`). Ollama 0.40.24.
- The model's default thinking level ("high") is not changed: A3 and A4 also ran with the model defaults. If the pilot fails on time, this is reported as the reason; the level is not tuned after the pilot.
- Code: `run_one.py` adds agent key `opencode-a5` (model and digest pinned; same opencode configuration as A3 and A4); `a5_run.py` is a copy of `a4_run.py` with A4 replaced by A5 (same pilot criteria of section 5, same order and stop rule). The A1, A2, A3 and A4 commands do not change. `progress.py` shows A5.
- Pilot: 10 runs (5 pilot tasks x 2 conditions, seed 42), pass criteria of section 5. If it passes, A5 gets 144 main runs and the addendum is frozen as v1.2 before the first A5 main run.
- gemma4 stays on the Mac until the author decides to remove it (its digests are recorded above).

## 2026-12-20 10:10 CET: gemma4 removed from the Mac (A4 finished)
- At the author's decision, after the 144 A4 main runs: the model data was saved first in `ollama/gemma4-provenance/` (`ollama show` and Modelfile of `gemma4:26b` and `gemma4-26b-64k`, the registry manifest of `gemma4:26b`, `tags.json` with digests 48eb98ec778c and 5466daf89901), then both models were removed. The A4 runs and their records are not changed.

## 2026-12-20 12:25 CET: A5 pilot with inkling-2-mini failed; A5 has no main runs
- 10 pilot runs ended at 11:47 CET (`pilot-a5/A5_PILOT_inkling-2-mini.json`). Three of the four pass criteria of addendum section 5 are not met:
  5 of 10 runs at the 900 s limit (allowed: at most 1); one MCP run with 34 calls (allowed: 1 to 25; the other MCP runs: 5, 17, 8, 7); median 893 s (allowed: at most 600). All code parses, and all 10 builds pass.
- As pre-specified, A5 gets no main runs and addendum v1.2 is not frozen. The thinking level and the time limit are not changed after the pilot. The paper reports A5 as a failed pilot, with the reason (time).
- No other candidate is added before the main analysis. The pilot runs stay in the replication package.

## 2026-12-20 12:35 CET: inkling-2-mini removed from the Mac (A5 pilot failed)
- At the author's decision, after the failed A5 pilot: the model data was saved first in `pilot-a5/` (`ollama show --verbose` and Modelfile of `inkling-2-mini:26b-a5b-iq4_NL`, its registry manifest, `ollama list` with digests 7a228e6f7e55 and 4159fc10e69e), then both models were removed. The pilot runs and their records are not changed.

## 2026-12-23 01:03 CET: A2 (Codex CLI) main runs finished
- The A2 runs stopped on 22 Dec 2026 at 20:54 CET because the Codex credit balance was 0 (not a protocol outcome). Runs resumed at 00:31 CET on 23 Dec after the credit reset.
- `preflight_main.sh` failed only on the Claude Code version (auto-updated to 2.1.354; pinned 2.1.325). No A1 run was made with the new version: A1 had finished (432 of 432). Codex 0.177.1 matched the pin, so only the A2 runs were started directly with `main_run.py --agents codex` (note in `runs/main_run.log`).
- 432 of 432 runs, build passed in 432, 0 at the time limit. 14 attempts hit the usage limit; as protocol 2.0 says, they are not results and are counted in the run flow only.
- Tables: `results/main_runs.csv` (1058 rows, SHA-256 598a2e7c0e37eb15…) and `results/main_runs_elements.csv` (SHA-256 de4ae6df6b427e5c…), from `postprocess.py --prefix S- --name main_runs`.

## 2026-12-23 02:05 CET: main analysis run; two additions written before they are run
- `mcp_paper_analysis.R` `run_all` ran unchanged on the two tables (R 4.5.3, glmmTMB, cloud environment). The primary model converged as binomial with an observation-level random effect (no fallback).
- 8.1 (invented components) could not be estimated: the beta-binomial fit returns no standard error (NaN), because runs with an invented component are rare in every cell. The Holm correction of 8.2b is therefore over the dose-response test alone (unchanged p).
- Addition 1 (not pre-specified, reported as such): for 8.1, the number of runs with at least one invented component, MCP vs no MCP, A1 and A2 pooled, with a two-sided Fisher exact test. No model.
- Addition 2 (software check, not a new analysis): R warned that glmmTMB was built with TMB 1.9.19 and runs with TMB 1.9.27. The primary model is refitted with `lme4::glmer` (same formula, binomial, observation-level random effect). If the H1 log-odds estimate differs by more than 0.05, the paper reports both fits.

## 2026-12-23 02:10 CET: results of the two additions
- Addition 1: runs with at least one invented component: 6 of 426 (no MCP) and 4 of 428 (MCP); Fisher exact test odds ratio 0.66, p = 0.55.
- Addition 2: `lme4::glmer` refit of the primary model gives the H1 contrast 0.688 (SE 0.272), against 0.688 (SE 0.273) with glmmTMB. The difference is below 0.05, so the paper reports the glmmTMB fit only.
- Outputs: `results/analysis/` (results.txt, cell_means.csv, flow.csv, a3_descriptive.csv, observed_shares.csv, results.rds).

## 2026-12-23 08:40 CET: added model check (not pre-specified), written before it is run
- Residual check of the primary model with DHARMa (1,000 simulations, seed 20261223): uniformity (Kolmogorov-Smirnov), dispersion and outlier tests on the simulated residuals.
- This is a check of the model, not a new analysis. If a test fails at alpha 0.05, the paper reports it, and the beta-binomial fallback is fitted as a sensitivity analysis and reported beside the primary result. The primary result does not change.
- 08:45 CET, result: binomial + OLRE model, uniformity KS D = 0.048, p = 0.042 (failed at 0.05); dispersion 1.039, p = 0.43; 0 outliers. As written above, the beta-binomial model was fitted: residuals uniformity p = 0.66, dispersion p = 1.00; H1 contrast 0.629 (SE 0.236, one-sided lower bound 0.24, p = 0.004); H2 chisq(2) = 10.33, p = 0.006. Same conclusions as the primary model; the paper reports both. Files: `results/analysis/dharma_check.txt`, `results/analysis/betabinomial_sensitivity.txt`.

## 2026-12-23 12:10 CET: sheet for the check of the element classes (protocol 5.1, addendum 8.4), correction before the sheet is made
- `make_validation_sheets.py ast` (draft 0.1, 18 Dec) drew from all runs with task ids S- and P- and more than 0 elements. Protocol 5.1 says: main runs with parsable code and a denominator above 0. The function now draws from main runs only (task id S-) of the v1.0 agents (claude, codex, opencode), without usage-limit records, with no parse error and a denominator above 0; seed 42, 30 runs. No sheet was made before this change.
- The sheet hides the run folder name, the condition, the agent and the script's class. Each case shows only the code files. The key (`ast_check_key_DO_NOT_OPEN.csv`) holds the run id and the script's class.
- An offline HTML app (`validation/ast_check_app.html`) shows the code with line numbers and records one of the 8 classes per element; it exports a CSV per rater. Rater 1 = the author; rater 2 is named before rater 2 starts (addendum 8.4).
