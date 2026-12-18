# Protocol v1.0: design-system context through MCP and the use of design-system components in agent-generated React code

Author: Stefan B. Aleksić (ORCID 0009-0009-1537-296X), Faculty of Technical Sciences, University "Privredna Akademija" Brčko.
Status: VERSION 1.0, frozen on 18 December 2026 before the first main run (git tag `protocol-v1.0` of this repository; Zenodo DOI from
the GitHub release). The SHA-256 of every file of the tag is in `SHA256SUMS`. The freeze moved forward from the planned date
(25 December): all pilot items and decision point 1 were settled on 18 December, and no item of this protocol waits for the ratings of the
raters (they validate the visual measure, not the design).
History before v1.0: draft 0.1 and 0.2 (17 and 18 December 2026). Changes from 0.1: primary model set to the binomial GLMM of
`mcp_analysis.R` (6.1); A3 model and its candidates (2.2); MCP protocol version and SDK recorded (4); popularity check of the two systems (2.1).
Writing rules: ASD-STE100 writing rules (Issue 9, without the dictionary), then C7.
Items that drafts 0.1 and 0.2 marked [PILOT] or [DECISION 24.12] were settled by the pilot (3.1) and decision point 1 (sections 2.2 and 4)
on 18 December 2026. The markers that stay in the text below show where a value came from; none is open.

## 1. Question and hypotheses

Question: When a coding agent gets the context of a design system through a Model Context Protocol (MCP) server, does it use more real components of that design system in the React code that it generates?

H1 (primary, directional): The share of real design-system components in the generated code is higher with the MCP server than without it.
H2 (secondary): The effect of H1 is different between a well-known system (Carbon) and a less-known system (Helsinki Design System, HDS). No direction.

## 2. Design

- Factors: condition (no MCP, MCP), system (Carbon, HDS), agent (3). (DESIGN.md is not a condition; decision in section 4.)
- Tasks: 36 per system, nested in system. Repeats: 3 per task, condition and agent.
- Runs: 36 × 2 systems × 2 conditions × 3 agents × 3 repeats = 1,296.
- Run order: random, seed 42, blocked by agent (agents run in parallel).

### 2.0 Execution of the main runs (added in v1.0)

- `ds-mcp/main_run.py`: one global order (`random.Random(42).shuffle` of the sorted list of the 1,296 combinations); one worker for each
  agent takes its runs in that order, one run at a time, so the three agents run in parallel. A combination with a finished `run.json`
  (no usage-limit hit) is skipped, so the script can stop and start again.
- Usage limit of a subscription: the run is recorded (`usage_limit_hit`), the worker waits 30 minutes and runs the same combination again.
  Such a run is not a result; the number of these runs is reported.
- A3 stop rule (3.1 item 2) is applied by the script after the first 36 finished A3 runs in the global order (`runs/A3_STOP_RULE.json`).
- `run_one.py` stops (exit 1, no run) if the A3 model digest or the GPU memory limit differs; the worker of that agent then stops.
- `ds-mcp/preflight_main.sh` checks tool versions, sign-ins, GPU memory limit, model digest, disk and the 72 references before the start
  (18 December 2026: 0 failed checks). `ds-mcp/main_start.sh` runs the preflight, then the runs with `caffeinate`.
- After the runs (also during them): `ds-mcp/postprocess.py` renders each built output (`render_runs.py`, same settings as the
  references, with axe-core), computes the similarity (`sim/similarity.py`), and writes one table of all runs (`results/main_runs.csv`,
  one row per run). The analysis reads only this table and the element files. Tested end to end on one pilot task on 18 December 2026.
- Tokens (5.5): `run_one.py` records the token totals of each run in one form for the three agents (`tokens`: new input, cached input,
  output, reasoning, turns), from the Claude Code result event, the Codex session file and the opencode step events (added 18 December 2026).

### 2.1 Systems and packages

| System | Package given to agents | Storybook for references |
|---|---|---|
| Carbon | `@carbon/react` 1.123.0 (`@carbon/styles` 1.122.0) | commit `f60c2c0`, v11 configuration |
| HDS | `hds-react` 6.0.9, `hds-core` 6.0.9, `hds-design-tokens` 6.0.9 | commit `714b900` |

The author selected HDS. Eligibility check: React npm package, Storybook, separate token package, open licence, active maintenance, lower popularity than Carbon.
Popularity, npm registry downloads API, 2026-11-18 to 2026-12-17 (checked 18 December 2026): `@carbon/react` 851,914; `hds-react` 27,618.

### 2.2 Agents

| Agent | Tool | Model | Access |
|---|---|---|---|
| A1 | Claude Code 2.1.325 | Claude Sonnet 5.5, effort medium (`--effort` and `CLAUDE_CODE_EFFORT_LEVEL`) | Claude Max subscription (sign-in 18 Dec 2026, valid to 17 Jan 2027) |
| A2 | Codex CLI 0.177.1 | gpt-6.2-sol, reasoning effort low (fixed with `-m` and `model_reasoning_effort`; author's choice 18 Dec 2026) | ChatGPT subscription (Plus in the pilot; the plan of each run is recorded as `plan_type`) |
| A3 | opencode 2.3.0 | qwen4:35b-a3b with a context of 65,536 tokens (Ollama model `qwen4-35b-a3b-64k`, `ollama/Modelfile.qwen4-35b-a3b-64k`, digest `2bc49ac25b16…`), local through Ollama 0.40.24, MLX runner, 100% GPU (confirmed by the pilot, 3.1) | none |

"Agent" means tool and model together. The paper does not compare models.
Effort rule (18 December 2026): each agent uses the default effort of its model, set explicitly in every run, so that a change of the
default does not change the runs. Sonnet 5.5: medium (Claude Code model configuration page). gpt-6.2-sol: low (Codex model list).
Claude Code isolation (18 December 2026): a test call listed 23 built-in tools in its init event (Task, WebSearch, Cron tools, Workflow and
others). The harness now passes `--tools Read,Write,Edit,Glob,Grep,Bash`, and `--allowedTools` allows Bash only for the build commands.
A2 model choice (18 December 2026): the account default was gpt-6.3-astra with effort medium. The author fixed gpt-6.2-sol ("fast, go-to
model for coding" in the Codex model list) with its default effort low, because the account default changes over time and because of the
usage limit of the subscription (about 50% of the weekly limit left on 18 December). Each run also records `model_reported`.
The open model must accept images, because the task input is an image (qwen3-coder:30b takes text only and was removed).
Status on 18 December 2026: qwen3-vl:30b was weak in the smoke test (invented HDS components, stopped at a question) and was removed;
qwen3.8:27b made 9 correct MCP calls in smoke test 3 but did not write `App.tsx` within 900 s; qwen4:35b-a3b was the next candidate
(37 GB; needs disk space and a higher GPU memory limit, set by the author).
qwen4:35b-a3b (18 December 2026): needs Ollama 0.40.22 or newer (the author updated Ollama to 0.40.24) and a GPU memory limit of
43,008 MB (`sudo sysctl iogpu.wired_limit_mb=43008`, set by the author; the setting does not survive a restart, so the run script checks it).
Ollama loaded it with a context of 32,768 tokens. In smoke test 7 the prompt grew to about 50,000 tokens, so the context was cut and the
agent lost the start of the task. Fix: a derived model with `PARAMETER num_ctx 65536` (same weights; 25 GB loaded, 100% GPU).
Smoke test 9 (Carbon, MCP, P-C-02): 52 s, 4 MCP calls, build passed, correct Carbon code.
`ollama show qwen4:35b-a3b` (18 December): architecture qwen4_moe, 57.2B parameters (as Ollama reports them), NVFP4 quantisation,
capabilities completion, vision, tools and thinking; thinking levels off, low, high, xhigh, default high.
Effort rule for A3 (18 December 2026, after the pilot): the thinking level is the model default (high). The default is part of the Ollama
model, so each run pins the model by its digest: `run_one.py` stops if `qwen4-35b-a3b-64k` does not have the digest `2bc49ac25b16…` or if
`iogpu.wired_limit_mb` is below 43,008 (the setting is lost on a restart of the Mac). Each A3 run records the full digest, the SHA-256 of the
`ollama show` output, the Ollama version and the GPU memory limit. (A level passed through opencode was not used: it could not be confirmed
from the logs that opencode sends it to Ollama.)
Rule for A3 (settled by the pilot, 3.1 item 2): projected time 2.3 days (limit 3 days); qwen4 stays A3, with the stop rule of 3.1 item 2.

### 2.3 Isolation

Each run starts in a new empty folder with a copy of the project scaffold. No user settings, skills, plugins, CLAUDE.md or AGENTS.md, and no MCP server other than the one of the condition. The run records the tool version, the model name and the list of tools that the agent had (from the agent's own log). [PILOT, confirmed in smoke tests 6 to 9 and the pilot]: checked for each agent from its first event.

Finding of 18 December 2026 (smoke test 1, Codex): with a ChatGPT sign-in, Codex installed the remote plugins of the account into the clean
`CODEX_HOME` (for example figma, github, gmail, product-design) and the agent used a plugin skill (`image-to-code`). App connectors are also on
by default. Fix in `run_one.py`: a new home `agent-homes/codex-isolated` with only a link to `auth.json`;
`--ignore-user-config`, `--ignore-rules`, `web_search="disabled"`, `skills.bundled.enabled=false`, and `--disable` for plugins, apps,
remote_plugin, skill_mcp_dependency_install, browser_use, browser_use_external, computer_use, image_generation, tool_suggest, goals, hooks
and multi_agent (names checked with `codex features list`, codex-cli 0.177.1; `--disable` stops on an unknown name).
Later on 18 December the harness also disables `memories` (off by default, but its database is in the Codex home and could carry
information from one run to the next if a default changes). Smoke test 6 (Codex, Carbon, MCP): 30 s, 2 MCP calls, build passed, no plugin,
app or skill used; about 113,000 tokens per run (103,000 from cache).

Finding of 18 December 2026 (smoke test 7, opencode): (1) opencode 2.3.0 takes its project folder from the `PWD` variable, not from the
working directory of the process, so the agent worked in the whole experiment folder and could read other runs; (2) it reads
`~/.config/opencode` whatever `OPENCODE_CONFIG_DIR` says, so it had the author's `browse` MCP server, and it had an `execute` tool;
(3) the `tools` key of the configuration did not remove tools. Fix in `run_one.py`: `PWD` set to the run folder for
all agents; for opencode a clean `HOME` (`agent-homes/opencode-home`) and a `permission` block: everything denied except read, write, edit,
glob, grep, list, the `ds_*` MCP tools, and shell for `npm run build` and `npm run typecheck` only; `external_directory` denied.
A permission test (18 December) confirmed: `ls ..` denied (shell), a read of `../` denied (external_directory), `npm run typecheck` allowed.
Note: `opencode debug config` and `debug agents` show the background service of the opencode desktop app, not the private server of
`run --standalone`; a test run checks the settings. opencode does not report the model in its log (`model_reported` is empty);
each run records the Ollama model digest instead.
Each run also records `model_reported` (Codex: from its session file), `agent_init` (Claude Code: tools, MCP servers, skills, slash
commands of the init event) and `usage_limit_hit`.

## 3. Tasks

- Source: Storybook stories of each system at the commit above. Draw v3 (`tasks/task_sample_v3.csv`, seed 42), with the eligibility rules in `tasks/README.md`.
- Strata: 5 compositions (census of verified composite stories) and 31 components (random, one story per component folder) per system.
- Pilot: 5 tasks that are not in the main sample (`tasks/pilot_tasks_v3.csv`). Pilot outputs are not analysed.
- Reference: a screenshot of the story from the Storybook built from the commit (render settings in 5.2). `reference/<system>/refs.csv`
  lists each reference with the SHA-256 of its PNG.
- Input to the agent: the reference screenshot (`reference.png`) and this prompt, the same in all conditions:

> Implement the user interface shown in reference.png as a React component in src/App.tsx, using {the Carbon Design System (@carbon/react) | the Helsinki Design System (hds-react)}. Match the layout, content and states shown in the image as closely as possible. The project is already set up: the design-system packages and their styles are installed and imported in src/main.tsx. Do not use reference.png in the code. Do not change src/main.tsx, index.html, package.json or vite.config.mjs, and do not install packages. When you finish, run `npm run build` and fix any errors.

(Text and order of sentences copied from `PROMPT` in `run_one.py` on 18 December 2026; draft 0.2 had two sentences in another order.)

- The prompt does not name the MCP server, components or story code.
- The harness removes `reference.png` after the agent stops and before the build. Code that uses it fails the build; the run records `uses_reference_png`.
- Agent settings that the scripted runs need (from the smoke test of 18 December): Codex `approval_policy="never"` and MCP tool approval mode `approve`; opencode tool `question` off. The MCP server marks all 4 tools read-only.
- Time limit per run: 15 minutes (900 s; confirmed by the pilot, 3.1 item 1).
- Capacity decision of the author (18 December 2026): if the Codex limit runs out, the author pays for more capacity (a higher plan or
  credits). A change of plan or credits does not change the model, the effort or any other setting of A2; each run records
  `codex_rate_limits` (with `plan_type`), so the runs before and after the change can be told apart.

### 3.1 Pilot results (18 December 2026, 15:04 to about 16:45; 30 runs, `runs/pilot_index.csv`; pilot outputs are not analysed)

Summary of all 30 runs (5 pilot tasks × 2 conditions × 3 agents, 1 repeat, random order, seed 42); the last run (qwen4, HDS, no MCP) ended at 900 s with a passing build:

| Agent | Condition | n | Build passed | Time-outs (900 s) | Agent time, median (max) | MCP calls per run |
|---|---|---|---|---|---|---|
| A1 Claude | no MCP | 5 | 5 | 0 | 15 s (37 s) | 0 |
| A1 Claude | MCP | 5 | 5 | 0 | 14 s (24 s) | 2, 0, 7, 1, 0 |
| A2 Codex | no MCP | 5 | 5 | 0 | 31 s (86 s) | 0 |
| A2 Codex | MCP | 5 | 5 | 0 | 34 s (89 s) | 2, 4, 4, 2, 2 |
| A3 qwen4 | no MCP | 5 | 3 | 3 (2 before the context fix) | 900 s (900 s) | 0 |
| A3 qwen4 | MCP | 5 | 4 | 1 | 348 s (900 s) | 7, 4, 7, 29, 39 |

Findings that set [PILOT] items:

1. Time limit: 900 s stays. No Claude or Codex run took more than 89 s; qwen4 runs after the context fix took 25 to 700 s, and one run
   reached 900 s.
2. A3 rule (2.2): qwen4 runs after the context fix (8 runs): median 301 s, mean about 436 s, two time-outs (P-C-03 MCP with 29 MCP calls;
   P-H-01 no MCP, with a passing build: the agent wrote the code and did not stop), one run of 700 s with 39 MCP calls (repeated calls).
   A time-out with parsable code stays in the primary analysis (6.2). Projection for 432 runs: about 2.3 days, below the limit of 3 days.
   Threshold for "unreliable tool calls", set now: a time-out rate above 20% or more than 20% of MCP runs with more than 25 MCP calls,
   in the first 36 A3 runs of the main experiment (one block). If the threshold is passed, stop A3, record a deviation, and report A3 as a
   limitation. qwen4 stays A3.
3. Manipulation check: 2 of 5 Claude MCP runs made no MCP call (Carbon); all Codex and qwen4 MCP runs made at least one call.
4. Codex capacity: about 0.35% of the weekly limit and about 1.5 to 2% of the 5-hour window per run on ChatGPT Plus (8 runs; the counters
   show whole percents). Mean 2.3 credits per run at the GPT-6.2 Sol rates (50 / 2.5 / 250 credits per 1M input, cached input and output
   tokens). The 432 Codex runs need about 1.5 weekly Plus windows; the capacity decision above applies.
5. Ceiling risk for H1: the primary outcome (share of real components) is 0.56 to 1.0 in the pilot, and 1.0 in about half of the runs in
   both conditions. The power simulation (6.5) uses the pilot variance; the paper reports the effect with its interval and the ceiling as a
   limitation. The outcome definition does not change after the pilot.
6. In the no-MCP condition, qwen4 read the source of the design-system package in `node_modules` for a long time. This is allowed (the
   package is part of the scaffold) and is the same for all agents; the run records it in the agent log.

## 4. Conditions

- No MCP: no MCP server.
- MCP: one local MCP server (`ds-mcp-server` 0.1.2; `@modelcontextprotocol/sdk` 1.32.3, which implements MCP revisions up to 2025-11-25; 0.1.2 also logs each `initialize` request with the client name, the requested and the agreed protocol version) for the system of the task, with 4 tools: `list_components`, `get_component_api`, `get_component_example`, `get_tokens`. Content comes only from the pinned packages (types and shipped CSS). Examples are generated from the required props, not from stories. Every call is logged. Each run also records the protocol version that the client and the server agree on.
- DESIGN.md (decision point 1, taken on 18 December 2026; the author delegated it): NOT a condition of this experiment. Reasons: (1) it adds
  648 runs (half again), which the Codex capacity (3.1 item 4) and the schedule do not allow; (2) the power simulation (6.5)
  is for two conditions; (3) DESIGN.md is a different treatment (the whole file is in the context, with no prop types), so it answers another
  question. The file (Google Labs format, lint with `@google/design.md` 0.5.0: no errors) stays in the replication package and goes to the
  journal extension.
- HDS icons (decision point 1, 18 December 2026): icons of both systems are counted apart (`ds_icon`) and are not in the denominator of the
  primary outcome. Carbon icons are in a separate package (`@carbon/icons-react`), HDS icons are exports of `hds-react` (`Icon*`). Counting
  only HDS icons as components would give HDS more easy hits. Contexts and providers are not UI elements. The rule is in `measure_ast.js`.

## 5. Outcomes

### 5.1 Primary outcome: share of real design-system components (from code)

Measure: `measure_ast.js` (Babel parser). Each JSX element of the files in `src/` (except `main.tsx`) gets one class:
`ds`, `ds_invalid` (imported from the system package but not an export of it), `ds_icon`, `native_ui`, `native_box`, `local`, `other_lib`, `unknown`.

Primary outcome per run: `ds / (ds + ds_invalid + native_ui + local + other_lib + unknown)`.
Generic containers (`native_box`: div, span, p and similar) and icons are not in the denominator.
A run with a denominator of 0 or a failed build: see 6.2.

Validation of the measure: manual check of the class of each element in 30 outputs drawn at random (seed 42) from the main runs with
parsable code and a denominator above 0, without the script's class on the sheet; report accuracy and Cohen's kappa (element level, 8 classes
and ds yes or no).

### 5.2 Secondary outcome 1: visual similarity

- Render: Playwright Chromium, viewport 1280 × 800, device scale factor 1, reduced motion, animations and transitions off; wait for network idle and fonts, then 500 ms; full-page screenshot. Closed overlay rule: if the page shows exactly one visible control and it is a button named open, toggle, launch or show, click it once and wait 800 ms. The same procedure renders the references and the outputs.
- Measure (`similarity.py`): crop to content (threshold 8, margin 16 px), pad both images with white to the same canvas; LPIPS (AlexNet, v0.1 weights) as the main visual measure; DINOv2-small cosine similarity and SSIM as exploratory measures.
- Validation: 2 raters rate visual similarity of the 27 rendered pilot pairs (`validation/rater_sheet.csv`, scale 1 = very different to
  7 = nearly identical; pairs in random order, blind to condition, agent and system label; key in `rater_key_DO_NOT_OPEN.csv`).
  Report the agreement of the two raters (weighted kappa and Spearman) and the Spearman correlation of the mean rating with each measure
  (expected direction: negative for LPIPS, positive for DINOv2 and SSIM).

### 5.3 Secondary outcome 2: element level

Unit: each JSX element (excluding `native_box` and icons). Outcome: the element is `ds` (yes or no).
Model: `ds ~ condition × system × agent + element_type + stratum + (1 | task/run)` (logistic, mixed).

### 5.4 Secondary outcome 3: accessibility of the generated code

axe-core (version recorded; tags wcag2a, wcag2aa, wcag21a, wcag21aa, wcag22aa) on each render. Outcomes: number of violations by impact; share of runs with no critical or serious violation. The reference stories give the baseline of each system.

### 5.5 Other recorded measures

Build success, render success, empty render, agent time, number of MCP calls by tool, tokens where the tool reports them, `ds_invalid` count (invented components), changes to scaffold files.

## 6. Analysis

### 6.1 Primary analysis

Model: binomial GLMM on the counts (`ds` of the denominator), logit link (glmmTMB):
`cbind(ds, denom - ds) ~ condition × system × agent + stratum + (1 + condition | task) + (1 | run)`.
The observation-level random effect `(1 | run)` takes overdispersion. If this model does not converge (no positive-definite Hessian), use a
beta-binomial model with the same fixed effects and `(1 + condition | task)`. Code: `ds-mcp/mcp_analysis.R` (`fit_primary`, `h1_test`), tested on simulated data.
Test of H1: the main effect of condition (average over systems and agents, equal weights, emmeans), one-sided, alpha = 0.05.
Test of H2: the condition × system interaction (likelihood-ratio test against the model without it), two-sided, alpha = 0.05.
Report: estimated marginal means and the difference between conditions with 95% intervals, for each system and each agent.

### 6.2 Failed runs

A run with a failed build or a failed render stays in the primary analysis if its code parses (the outcome comes from code). A run with no parsable code or a denominator of 0 is excluded from the primary analysis and counted. Sensitivity analyses: (1) only runs with a successful build; (2) only repeat 1.

### 6.3 Manipulation check

For each MCP run: the number of MCP tool calls from the server log. Report the share of MCP runs with no call. For each no-MCP run: confirm that no MCP server was available (agent log).

### 6.4 Exploratory analyses (supplementary material)

- Effect by stratum (composition, component): descriptive, with intervals; no confirmatory test (only 10 compositions in total).
- Predictive layer: outcome = run failure: primary outcome below 0.5, or a denominator of 0, or no parsable code, or a failed render
  (set at the freeze). Predictors: condition, system, agent, stratum, and the content area of the reference (pixels after the crop of 5.2).
  Classifiers (scikit-learn): logistic regression with L2 penalty (C in {0.01, 0.1, 1, 10}); random forest (500 trees, min_samples_leaf in
  {1, 3, 5}); gradient boosting (HistGradientBoostingClassifier, learning_rate in {0.05, 0.1}, max_depth in {2, 3}); neural network
  (MLPClassifier, hidden layers in {(16,), (32,), (32, 16)}, alpha in {1e-4, 1e-3, 1e-2}, early stopping, max_iter 2000).
  Nested cross-validation grouped by task (outer GroupKFold 5, inner GroupKFold 3, 10 repeats with shuffled task groups, seed 42); AUC and
  Brier score. SHAP values (permutation explainer) for all classifiers on the outer test folds.

### 6.5 Sample size

Simulation of power for H1 (18 December 2026, after the pilot; R 4.5.3, glmmTMB, emmeans; `fit_primary` and `h1_test` of `mcp_analysis.R`).
Inputs from the pilot (28 runs with a denominator above 0; file `pilot_runs_for_power.csv`): a binomial GLMM with
agent and system, a random task intercept and an observation-level random effect gave an intercept of 2.54 on the logit scale (share 0.927
for Carbon and Claude), an HDS effect of -0.90, agent effects near 0, a task SD of 1.10, and a run SD near 0 (not estimable from 30 runs).
Denominators of each simulated run are drawn from the 28 pilot denominators (median 3, mean 7.8). Assumed, not estimated: SD of the
condition slope by task 0.4; run SD 0.5 (sensitivity: 1.0). Full design: 36 tasks per system, 2 conditions, 3 agents, 3 repeats (1,296 runs).
200 simulations for each scenario; seeds fixed; one-sided test of H1 at alpha 0.05.

| Effect of MCP (log odds) | Share, no MCP → MCP (Carbon, Claude) | Power (run SD 0.5) | Power (run SD 1.0) |
|---|---|---|---|
| 0 | 0.927 → 0.927 | 0.065 (type I error) | — |
| 0.15 | 0.927 → 0.936 | 0.380 | — |
| 0.30 | 0.927 → 0.945 | 0.855 | 0.770 |
| 0.50 | 0.927 → 0.954 | 0.995 | 0.985 |
| 0.75 | 0.927 → 0.964 | 1.000 | — |

Result file: `results/power_h1_from_pilot.csv`. No fit failed; the beta-binomial fallback was used in 0 to 6 of 200 fits for each scenario.
Interpretation: in spite of the high share without MCP (ceiling risk, 3.1 item 5), the design has power of about 0.8 for an effect of
0.30 on the log-odds scale (odds ratio 1.35) and above 0.98 for 0.50. It does not have enough power for an effect of 0.15 or less. The
sample size does not change. The paper reports the minimum effect that the design can detect (about 0.30 log odds) with this simulation.
Limits: the pilot has only 5 tasks, so the task SD is uncertain; the slope and run SDs are assumptions; the Monte Carlo error of each power
value is about ±0.03; R warned that glmmTMB was built with another TMB version (results were stable across all 1,400 fits).

## 7. Deviations

Each change after the freeze goes into `DEVIATIONS.md` of this repository before the affected runs, with the date and the reason.
Changes before the freeze are in `tasks/README.md` (draw v2 → v3) and in the history at the top of this file. A change of the ChatGPT plan
for capacity is not a deviation (3, capacity decision), but its date goes into `DEVIATIONS.md`.

## 8. Materials

In this repository at the tag (SHA-256 in `SHA256SUMS`): MCP server and its data, DESIGN.md files, scaffold (without `node_modules`, with
the lock files), harness (`run_one.py`, `main_run.py`, `postprocess.py`, preflight), renderer (`render.mjs`, `render_refs.py`), measures
(`measure_ast.js`, `similarity.py`), task files, the list of references with SHA-256, the Ollama Modelfile, the analysis code and the power
simulation result. Not in this repository: subscription credentials, the model weights (identified by digest), the built Storybooks
(identified by commit). The outputs, logs and renders of the runs go into a separate replication package with its own DOI.
