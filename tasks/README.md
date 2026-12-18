# MCP experiment: task draw (18 Dec 2026)

Sources (shallow clones): HDS `City-of-Helsinki/helsinki-design-system` commit 714b9008f431b575db54a7735c8b3a50300d8a30;
Carbon `carbon-design-system/carbon` commit f60c2c020b469edc7f4010469ba50ac21439203d.

Rules: Project doc `claude/infoteh-2027-mcp-plan.md`, section 7b (approved by Stefan 2026-12-18 10:08) and the decision of 10:2x
("Dva sloja"): komponenta = random, seed 42, one story per exported component folder; kompozicija = verified composite stories.

Order of work (disclosed): `draw_tasks.py` (v1 inventory, heuristic strata) showed too few form/screen stories.
`exports.py` and `draw_tasks_v2.py` classify by design-system component families and exported folders. The v2 draw was run three
times while eligibility rules were fixed: (1) Carbon examples were wrongly ineligible (import detection); (2) HDS login stories need an
external OIDC server and were excluded; (3) Carbon examples are eligible only if their external imports are @carbon/react, its icons,
react, classnames, prop-types or storybook/actions, and utility demos (DateTimeFormat, makeDraggable, Carousel) are not screens.
These fixes concern eligibility, not which tasks MCP would help with. The final sample is `task_sample_v2.csv`.

Result: 36 tasks per system: 29 komponenta + 7 kompozicija. HDS kompozicija is a census (7 verified composite stories; the three
validation forms show one form and count once, pick by seed: Dynamic). Carbon kompozicija: 7 of 14 eligible, seed 42.
Each drawn story is still checked by rendering it in isolation during the build; a story that does not render is replaced by the
next one in its seeded order, and the replacement is logged.

## Allocation and pilot (decided by Claude at Stefan's request, 18 Dec 2026 10:13: "sredi kako je pravilno")

Final allocation: 29 komponenta + 7 kompozicija per system (36 + 36). Reasons:
1. Equal counts per system and stratum keep system and condition balanced in the mixed model.
2. Kompozicija takes the most that both systems can give: HDS has 7 eligible composite stories (census), so Carbon gets 7 of its 14.
3. Komponenta fills each system to 36 tasks, the number in the power plan.
Consequence: only 14 composite tasks in total. The effect of MCP by stratum (condition x stratum) is a secondary, descriptive analysis
with intervals; no confirmatory test of that interaction is claimed. The primary analysis weights every task equally.

Pilot (`pilot_tasks.csv`, `draw_pilot.py`, seed 42): 5 tasks drawn only from eligible stories outside the main sample and from component
folders not used in the main sample. HDS kompozicija in the pilot is `validationHybrid`; it shows the same form as the main task
`validationDynamic` (HDS has no other eligible composite story). The prompt and the pipeline are fixed before the pilot, the pilot tunes
no task, and pilot outputs are never part of the analysis.

## v3 (18 Dec 2026): correction before any agent run

The Carbon Storybook of commit `f60c2c0` that matches `@carbon/react` 1.123.0 (v11, `storybook build`) excludes the pattern
examples migrated from `@carbon/ibm-products` (`packages/react/product-migrated-components.mjs`: "v12-only; exclude from v11 Storybook").
All 9 Carbon examples of the v2 composite pool are in that list: they are not part of the library version that the agents get,
and they do not render in the v11 Storybook. Found while rendering the references locally (6 of the 7 Carbon composites had no story).

New eligibility rule (added to rules 7b): the story is in the index of the Storybook built from the sampled commit
(`carbon_v11_local_index.json`, SHA-256 in SHA256SUMS).

- Carbon composite pool: 14 -> 5 (the verified v11 composites). Census, as for HDS.
- Composites per system: K = min(7, 5) = 5. HDS: 5 of 7 by seed `42-HDS-kompozicija-v3`; dropped Fieldset WithSelectionGroup and Stepper SimpleFormExample.
- Component stratum: 31 per system = the 29 of v2 unchanged + the next 2 in the same v2 order.
- Pilot v3: Carbon has no v11 composite outside the main sample, so the Carbon pilot is 3 component tasks; the v2 pilot order is kept
  where still valid (GenerateAnAPIKey replaced by Checkbox Default).
- Files: `draw_tasks_v3.py`, `draw_pilot_v3.py`, `task_sample_v3.csv`, `pilot_tasks_v3.csv`, `task_draw_log_v3.tsv`. v2 files are kept unchanged.

Rule B (18 Dec 2026, same day, after the reference renders and before any agent run): stories under the Storybook top-level titles
Preview, Deprecated, Hooks, Helpers and Utilities are excluded (Carbon `preview__*` components are not stable; rule 7b already excludes
experimental and deprecated stories; hooks and utilities are not UI components). The renders showed Preview/Dialog, Preview/DatePicker and
Preview/OverflowMenuV2 (with a deprecation notice) in the sample. Applied to both systems (`hds_local_index.json`); it removes only these
3 Carbon stories, replaced by the next in the same order (Breadcrumb Default, DatePicker Default, ProgressBar Determinate).
Pilot Carbon: Search Expandable, Checkbox Default, Coachmark Floating (useContextMenu is under Hooks).
Render rule: a story whose page shows one visible control, a button named open/toggle/launch/show, is captured after one click (render.mjs).
