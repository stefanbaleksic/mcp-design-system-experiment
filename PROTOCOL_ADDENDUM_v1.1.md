# Protocol addendum v1.1: exploratory open-weight agent A4 and added pre-specified secondary analyses

Author: Stefan B. Aleksić (ORCID 0009-0009-1537-296X).
Status: VERSION 1.1, frozen on 19 December 2026 after the gemma4:26b pilot and before the first A4 main run (git tag `protocol-v1.1`;
Zenodo DOI from the GitHub release). Written by Claude for the author.
History: 0.1 first draft; 0.2 harness and order made exact; 0.3 criterion 7 (image input) added and criterion 4 moved to the order of
preference; 0.4 the model without image input that was tried first is removed from this addendum at the author's decision (the record of
that attempt stays in `DEVIATIONS.md`, 19 December 2026); 0.5 muse-glimmer did not pass the pilot (`DEVIATIONS.md`, 19 December 2026,
15:10), and gemma4:26b was checked against the criteria and added as the next candidate; 0.6 (16:10 CET, during the gemma4 pilot, before its
result was known) the rule "first candidate that passes" is replaced by "all eligible candidates, all results reported" (section 2b);
0.7 (16:20 CET) section 8 adds pre-specified secondary analyses of A1 and A2 and a second rater, at the author's decision; 1.1 (17:55 CET)
the gemma4:26b pilot passed (section 5a), and the addendum is frozen.
Relation to v1.0: this addendum does not change v1.0. H1, H2, the primary model and the confirmatory agents (A1, A2) stay as in v1.0 and
`DEVIATIONS.md` (19 December 2026). A4 is EXPLORATORY. No result of A4 enters the tests of H1 or H2.
Writing rules: ASD-STE100 writing rules (Issue 9, without the dictionary), then C7.

## 1. Reason

On 19 December 2026, agent A3 (opencode 2.3.0 with qwen4:35b-a3b) stopped by the rule of v1.0 section 3.1: 9 of its first 36 runs
reached the 900 s limit, and 3 of its 14 MCP runs made more than 25 MCP calls (`runs/A3_STOP_RULE.json`). v1.0 says that qwen4 stays A3,
so no model replaces A3. The paper claims an open-weight agent that runs locally as one of its extensions of earlier work. With 36 runs of
A3 only, that claim rests on little data. This addendum adds a separate, exploratory agent A4 to give descriptive evidence for that claim.

What was known when this addendum was written: the outcome of the A3 stop rule; the run counts, times and build results of all agents.
No analysis of the primary outcome (share of real components) by condition had been done for any agent. The model of A4 is chosen by the
rule of section 2 before any A4 main run.

## 2. Choice of the A4 model (rule set before any A4 main run)

Source: Ollama library, category "tools", read on 19 December 2026.
Criteria, all required:
1. Open weights with an open licence stated on the model page (Apache 2.0, MIT or similar).
2. Tool calling in Ollama (tag "tools").
3. A model family different from Qwen, so that A4 is not a second Qwen agent.
4. A 4-bit build of at most 25 GB, so that it runs with a 65,536-token context in the 48 GB of the Mac, next to the other processes.
5. Released or updated in 2026, with a stated result on an MCP or agentic-coding benchmark.
6. Image input (tag "vision"), because the input of each task is a screenshot (v1.0 section 3).
Order of preference among eligible models: mixture of experts with at most 3B active parameters first, because A3 failed mainly on time
(median about 10 minutes for each run on this Mac). The pilot criterion on time (section 5) tests the speed of the chosen model.

Candidates that meet all required criteria, in the order in which they were tried:
1. `muse-glimmer:30b` (Meta; Apache 2.0; 30B; 18 GB; context 128K; vision, tools, thinking; stated MCP-Atlas 75.5). Its page does not
   state the active parameters. Pilot not passed: 3 of 10 runs at the time limit, median 746.7 s (`pilot-a4/`).
2. `gemma4:26b` (Google; Apache 2.0; mixture of experts, 26.2B total, 3.8B active; tag as pulled on 19 December 2026: NVFP4, 16 GB,
   digest 48eb98ec778c, local model `gemma4-26b-64k` digest 5466daf89901; context 256K; vision, tools,
   thinking; released 2026; stated Tau2 68.2% and LiveCodeBench v6 77.1%). Checked on 19 December 2026 (Ollama library page and the
   Gemma 4 announcement) after muse-glimmer failed the pilot. Pilot passed (section 5a): gemma4:26b is A4.
Not eligible: models without image input (criterion 6); `nemotron-3.5-lightning` (licence not stated on the page; text input
only); Qwen models (criterion 3); cloud-only models (criterion 1 and local).
Not yet checked against all criteria (model pages not read in full): `bonsai-2`, `inkling-2-mini`. They are checked in this order after
the gemma4:26b pilot, whatever its result (section 2b).

### 2b. All eligible candidates, all results (rule of draft 0.6)

Every candidate that meets the required criteria gets the pilot of section 5, in this order: muse-glimmer:30b (done), gemma4:26b,
bonsai-2, inkling-2-mini. bonsai-2 and inkling-2-mini are first checked against the criteria; a model that fails a criterion is not
piloted, and the reason is reported. The paper reports the pilot result of every candidate (time-limit share, median agent time, parsable
code, MCP calls), whether it passes or not. Each candidate that passes gets its own 144 main runs (section 4), one model at a time, in the
order above; each such model is a separate exploratory agent (A4, A5, ...) with its own agent key and run folder names. No model is left
out of the report because of its result. The digests and pilot results of candidates piloted after the freeze of v1.1 go into a further
addendum (v1.2) before their main runs.
The vendor benchmark values above are claims of the model pages, not results of this study.

## 3. Agent A4

- Tool: opencode 2.3.0, the same tool, configuration, permissions, isolation and prompt as A3 (v1.0 sections 2.2, 2.3). Only the model
  differs, so A3 and A4 differ only in the model.
- Model: the chosen candidate through Ollama 0.40.24, with an Ollama Modelfile that sets `num_ctx` 65536 (as for A3), thinking at the model
  default. The run pins the model by its digest, as for A3; the digest is recorded at the freeze.
- Time limit: 900 s, as for all agents.
- Harness: `run_one.py` gets a fourth agent key, `opencode-a4`, with its own model name and digest (additive change; the A1 and A2
  commands do not change). `ds-mcp/a4_run.py` runs the pilot and the main A4 runs; `main_run.py` does not change, so the order of the A1 and
  A2 runs does not change. `progress.py` shows A4.

## 4. Design of A4

- Tasks: the same 36 tasks of each system (v1.0 section 3).
- Conditions: no MCP and MCP (v1.0 section 4).
- Repeats: 1 (repeat r1 only).
- Runs: 36 × 2 systems × 2 conditions × 1 = 144.
- Order: the global order of v1.0 (`random.Random(42).shuffle` of the sorted combinations) restricted to A3 and r1, with A3 replaced by
  A4. Thus A4 gets the same task and condition sequence that A3 had.
- Stop rule: the rule of v1.0 section 3.1, applied to the first 36 A4 runs (time-limit share above 20%, or more than 20% of MCP runs with
  more than 25 MCP calls). If it is met, A4 stops, and the paper reports A4 like A3.
- A4 runs in parallel with the remaining A2 runs. A2 does not use the GPU.

## 5. Pilot of A4 (before the freeze of this addendum)

- Tasks: the 5 pilot tasks of v1.0 section 3.1 (not analysed), both conditions, 1 run each: 10 runs.
- Pass criteria, all required: at most 1 of the 10 runs reaches the time limit; every run writes code that parses; every MCP run makes
  at least 1 MCP call and at most 25; median agent time at most 600 s.
- The pilot outputs are not analysed. The pilot sets only the model choice, the digest and the Modelfile.

### 5a. Pilot results

| Model | Runs | At the time limit | Median agent time | Parsable code | MCP calls (MCP runs) | Result |
|---|---|---|---|---|---|---|
| muse-glimmer:30b (digest 702d2d4f9501) | 10 | 3 | 746.7 s | 10 of 10 | 16, 7, 11, 3, 10 | not passed |
| gemma4:26b (`gemma4-26b-64k`, digest 5466daf89901) | 10 | 1 | 198.75 s | 10 of 10 | 14, 8, 8, 7, 7 | passed |

Sources: `pilot-a4/A4_PILOT_muse-glimmer.json`, `pilot-a4/A4_PILOT_gemma4-26b.json` (copies of `runs/A4_PILOT.json`). The gemma4 pilot ran
from 15:58 to 16:46 CET on 19 December 2026. A4 = opencode 2.3.0 with `gemma4-26b-64k` (Modelfile `pilot-a4/Modelfile.gemma4-26b-64k`:
FROM gemma4:26b, num_ctx 65536; `ollama show` in `pilot-a4/show_gemma4-26b-64k.txt`); `run_one.py` pins digest 5466daf89901.

## 6. Analysis of A4 (exploratory)

- Run flow as in v1.0 section 6.2.
- Descriptive: share of real components by condition and system (number of runs, mean, median), manipulation check (share of MCP runs with
  no MCP call; median MCP calls), agent time and tokens.
- Exploratory model: binomial GLMM of v1.0 section 6.1 for A4 alone, without the agent term (condition × system + stratum; random intercept
  and condition slope by task; observation-level random effect; beta-binomial if it does not converge). The paper reports the estimate of
  the condition effect with its 95% interval and no test of H1 or H2. With 1 repeat, the power of this model is lower than in v1.0 section 6.5.
- Comparison of A3 and A4: descriptive only (time-limit share, MCP calls, share of real components).

## 7. Deviations and materials

Changes after the freeze of this addendum go into `DEVIATIONS.md` before the affected runs. Materials added at the tag: this file, the A4
Modelfile, the changed `run_one.py` and `progress.py`, the new `a4_run.py`, the changed `mcp_paper_analysis.R` (section 8), and the pilot results
(`pilot-a4/`). The A4 outputs go into the replication package. Pilots and main runs of later candidates (section 2b) go into addendum v1.2.

## 8. Added pre-specified secondary analyses of A1 and A2 (draft 0.7, 19 December 2026, 16:20 CET)

When this section was written, no outcome of any main run had been analysed by condition. `postprocess.py` had been run only on pilot runs
(`results/pilot_runs.csv`, `results/smoke_postprocess.csv`), and no table or model of the primary or secondary outcomes of the main runs
existed. The progress page shows only counts, times, time-limit hits and build results by agent. The analyses below use the confirmatory agents A1 and A2
(v1.0 and `DEVIATIONS.md`, 19 December 2026). They do not change H1, H2 or the primary analysis of v1.0 section 6.1. They are secondary:
the tests of 8.1 and 8.2b form one family, and the paper reports Holm-adjusted p values for them (two-sided, alpha 0.05).

### 8.1 Invented components

- Outcome: for each run, the share of invented names among the elements imported from the system package:
  `ds_invalid / (ds + ds_invalid)` (v1.0 section 5.1: `ds_invalid` is a name that the code imports from the system package but that the
  package does not export). Runs with `ds + ds_invalid = 0` are left out and counted.
- Model: binomial GLMM with the structure of v1.0 section 6.1 (condition × system × agent + stratum; random intercept and condition slope
  by task; observation-level random effect; beta-binomial if it does not converge). Test: main effect of the condition, averaged over
  systems and agents.
- Descriptive: share of runs with at least one invented name, by condition, system and agent.
- Reason: a recent survey names invented or omitted elements as an open problem of image-to-code generation.

### 8.2 Use of the MCP server

- 8.2a Descriptive: share of MCP runs with no MCP call, and median calls, by agent and system (as v1.0 section 6.3), and the calls by tool.
- 8.2b Dose-response, MCP runs only: primary outcome (v1.0 section 5.1) with log(1 + number of MCP calls) as a fixed effect, plus
  system, agent and stratum; random intercept by task; observation-level random effect. Test: the slope of log(1 + calls).
- 8.2c Runs that used the server: the H1 contrast repeated with only the MCP runs that made at least one call, against all no-MCP runs.
  This comparison is not randomised (the agent chooses to call), so it is reported as a description with its interval and no test.

### 8.3 Smallest effect of interest for H1

- The H1 contrast (v1.0 section 6.1) is also read against an equivalence region of plus or minus 0.30 on the log-odds scale (odds ratio
  1/1.35 to 1.35). The bound is the effect for which the power simulation gave a power of 0.855 (0.770 with the larger run variance; v1.0 section 6.5). It is set by
  the sensitivity of the design, not by a practical threshold, and the paper says so.
- Two one-sided tests at alpha 0.05 (90% interval). If the 90% interval lies inside the region, the paper states that the effect is
  smaller than the design can resolve. If H1 is significant, this reading is not needed. This reading does not replace the test of H1.

### 8.4 Second rater for the check of the element classes

- v1.0 section 5.1 has the author check the class of each element in 30 random outputs (seed 42). A second rater, JOHN DOE (placeholder:
  the name is set before the second rater starts), classifies the same elements independently, with no knowledge of the condition, of the
  agent or of the class that the script gave, and with the same codebook as the author.
- Reported: Cohen's kappa between the two raters, and accuracy and kappa of each rater against the script (8 classes, and real component
  yes or no), with 95% bootstrap intervals over runs. The raters resolve disagreements only after the kappas are computed; the resolved
  classes give a third accuracy of the script.

