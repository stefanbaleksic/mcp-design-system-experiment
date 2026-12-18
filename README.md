# MCP design-system experiment

Pre-registered experiment: does a coding agent use more real components of a design system in the React code that it makes from a
screenshot when it gets the context of the design system through a Model Context Protocol (MCP) server?

- Protocol: [`PROTOCOL.md`](PROTOCOL.md), version 1.0, frozen on 18 December 2026 before the first main run (tag `protocol-v1.0`).
- Zenodo: version `protocol-v1.0` [10.5281/zenodo.25395366](https://doi.org/10.5281/zenodo.25395366); all versions (concept DOI)
  [10.5281/zenodo.25395365](https://doi.org/10.5281/zenodo.25395365).
- Design: 2 conditions (no MCP, MCP) × 2 design systems (Carbon, Helsinki Design System) × 3 agents (Claude Code, Codex CLI, opencode with a
  local open-weight model) × 36 tasks per system × 3 repeats = 1,296 runs.
- Deviations after the freeze: [`DEVIATIONS.md`](DEVIATIONS.md).
- SHA-256 of every file at the tag: `SHA256SUMS`.

| Folder | Content |
|---|---|
| `ds-mcp/ds-mcp-server/` | MCP server (4 read-only tools) and its data, built from the pinned npm packages |
| `ds-mcp/extract/`, `ds-mcp/designmd/` | Extraction of component APIs and tokens; DESIGN.md files (not a condition, see protocol 4) |
| `ds-mcp/` | Harness: `run_one.py` (one run), `main_run.py` (all main runs), `postprocess.py`, preflight, `mcp_analysis.R` |
| `ds-mcp/measure/` | `measure_ast.js`: classification of each JSX element (primary outcome) |
| `scaffold/` | Vite + React + TypeScript project of each system (lock files; no `node_modules`) |
| `tasks/` | Story inventory, eligibility rules, draw scripts and samples (seed 42) |
| `reference/` | List of the reference screenshots with SHA-256 (the images go into the replication package) |
| `render/`, `sim/` | Renderer (Playwright, axe-core) and visual similarity (LPIPS, DINOv2, SSIM) |
| `ollama/` | Modelfile of the open model (context 65,536 tokens); the weights are identified by digest |
| `results/` | Pilot measures used for the power simulation |

Not here: subscription credentials, model weights, built Storybooks (identified by commit), and the outputs of the runs (separate
replication package with its own DOI).

Licence: documents CC BY 4.0; code MIT (see `LICENSE`). The design systems keep their own licences (Carbon: Apache-2.0; HDS: MIT).

Author: Stefan B. Aleksić, ORCID 0009-0009-1537-296X, Faculty of Technical Sciences, University "Privredna Akademija" Brčko.
