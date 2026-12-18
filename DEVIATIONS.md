# Deviations from protocol v1.0

Each change after the freeze (tag `protocol-v1.0`) is recorded here before the affected runs, with the date and the reason (protocol 7).

| Date | Protocol section | Change | Reason | Commit |
|---|---|---|---|---|
| 2026-12-18 | 2.0, 5.3, 6 | Analysis code only, after the tag and before any analysis: `postprocess.py` also writes the element table (`results/main_runs_elements.csv`, one row per JSX element with the design factors of its run); `ds-mcp/mcp_paper_analysis.R` added: it implements 5.2 to 6.3 as written (primary model, H1, H2, sensitivity, manipulation check, LPIPS, axe-core, element model, cost) and the figures; tested on simulated data. | The frozen protocol names these analyses; the code that runs them was not complete at the tag. No run, task, measure or outcome definition changes. | this commit |
