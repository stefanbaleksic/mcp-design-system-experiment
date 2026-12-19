# Protocol addendum v1.1: exploratory open-weight agent A4

Author: Stefan B. Aleksić (ORCID 0009-0009-1537-296X).
Status: DRAFT 0.3, 19 December 2026 (written by Claude for the author).
History: 0.1 first draft; 0.2 harness and order made exact, flint-1.1 downloaded after the author's choice; 0.3 criterion 7 (image
input) added after flint-1.1 failed at its first pilot runs (section 2a), and criterion 4 moved from "required" to "order of preference". It becomes v1.1 when it is frozen (git tag `protocol-v1.1`,
Zenodo DOI) after the A4 pilot (section 5) and before the first A4 main run.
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
rule of section 2 before any A4 main run. Section 2a reports the first choice (flint-1.1), which failed at the pilot.

## 2. Choice of the A4 model (rule set before the download)

Source: Ollama library, category "tools", read on 19 December 2026.
Criteria, all required:
1. Open weights with an open licence stated on the model page (Apache 2.0, MIT or similar).
2. Tool calling in Ollama (tag "tools").
3. A model family different from Qwen, so that A4 is not a second Qwen agent.
4. (Moved in draft 0.3 to the order of preference below.)
5. A 4-bit build of at most 25 GB, so that it runs with a 65,536-token context in the 48 GB of the Mac, next to the other processes.
6. Released or updated in 2026, with a stated result on an MCP or agentic-coding benchmark.
7. Image input (tag "vision"), because the input of each task is a screenshot (v1.0 section 3). Added in draft 0.3 (section 2a).
Order of preference among eligible models: mixture of experts with at most 3B active parameters first, because A3 failed mainly on time
(median about 10 minutes for each run on this Mac). The pilot criterion on time (section 5) tests the speed of the chosen model.

Candidate that meets all required criteria (draft 0.3):
1. `muse-glimmer:30b` (Meta; Apache 2.0; 30B; 18 GB; context 128K; vision, tools, thinking; stated MCP-Atlas 75.5). Its page does not
   state the active parameters.
Not eligible: `flint-1.1` (no image input, criterion 7; see 2a); `nemotron-3.5-lightning` (licence not stated on the page; text input
only); Qwen models (criterion 3); cloud-only models (criterion 1 and local).
Not yet checked against all criteria (model pages not read in full): `gemma4`, `bonsai-2`, `inkling-2-mini`. They are checked in this
order only if muse-glimmer fails the pilot.

### 2a. Failed first choice: flint-1.1 (19 December 2026)

Draft 0.2 had no criterion on image input. flint-1.1 (`flint-1.1-64k`, digest 6b1a105660e7) was chosen by the author and downloaded.
In the first 5 pilot runs, opencode stopped after 5 to 9 s with the Ollama error "Multimodal data provided, but model does not support
multimodal requests" (HTTP 400): the model cannot read the screenshot. The pilot was stopped by hand during the sixth run. The 6 run
folders are kept in `runs/_a4_flint_invalid/` and are not analysed. No A4 result exists from flint-1.1. Criterion 7 was then added.

A4 is the first candidate that passes the pilot (section 5). If no candidate passes, there is no A4, and the paper reports this.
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
Modelfile, the changed `run_one.py` and `progress.py`, the new `a4_run.py`, and the A4 pilot result (`runs/A4_PILOT.json`). The A4 outputs go into the replication package.
