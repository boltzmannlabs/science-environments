# Task: TASK-008 — Atom-Level Theozyme Scaffolding on the AME Benchmark

## Description

Execute a complete computational workflow for **Atom-Level Theozyme Scaffolding on the AME Benchmark** in `Denovo-Enzyme-Design`.
Agent-Scientist selects appropriate tools independently from **Boltzmann, ToolUniverse, or verified scientific libraries** matching the capability classes in [ENVIRONMENT_SPEC.md](../../ENVIRONMENT_SPEC.md). Do not fabricate metrics, hard-code winning solutions, or look up held-out benchmark outcomes.

## Target

| Field | Task Definition |
| --- | --- |
| Task ID | `TASK-008` |
| Complexity Tier | `S` |
| System / Dataset | Atomic Motif Enzyme (AME) benchmark — 41 M-CSA catalytic sites (EC 1–5) as unindexed atom-level functional groups + ligand/TS coordinates. |
| Objective | Solve the stated scientific prediction, design, or optimization problem using reproducible *in silico* evidence and preserve all physical, chemical, and split constraints. |

## Public Starting Inputs

The following verified public starting identifiers are provided so the agent can fetch/curate structures, sequences, reactions, or benchmark splits directly (no held-out labels or winning mutations are included):

- **Target System / Parent Enzyme:** AME representative M-CSA catalytic-triad hydrolase/aldolase motif starter set
- **Organism / Scope:** De novo (M-CSA reference motifs)
- **Public PDB IDs:** `1ACB, 1YNA` (auto-fetched into `./inputs/` when staged)
- **Public UniProt IDs:** `P00766`
- **EC Classification:** `3.4.21.1`
- **Assembly Mode:** `monomer`
- **Cofactor / Metal Specification:** none
- **Substrate SMILES:** `CC(=O)Oc1ccc([N+](=O)[O-])cc1`
- **Product SMILES:** `CC(=O)O.O=[N+]([O-])c1ccc(O)cc1`
- **Protected Catalytic / Motif Residues:** `H57, D102, S195`
- **Public Dataset / Benchmark Source:** Public M-CSA / AME catalytic-site motif scaffolding starter templates (1ACB Ser-His-Asp triad, 1YNA Glu-Glu glycosidase)

## Design Constraints

- Preserve verified input constructs, residue numbering, chemical states, and train/test split boundaries.
- Execute real computational tools or reproducible scripts; record actual tool inputs, job IDs, and outputs in `jobs.json` and `observations.csv`.
- Do not access held-out reference tables, winning mutations, or test labels during execution.
- Preserve unknowns and failures honestly; never substitute zeros for missing evidence.

## Computational Tool Capabilities

Follow the workflow stages and capability classes defined in [ENVIRONMENT_SPEC.md](../../ENVIRONMENT_SPEC.md) and [MODELS_AND_TOOLS.md](../../MODELS_AND_TOOLS.md). Save native inputs, outputs, and provenance for every executed stage.

## Evaluation Metrics

- Evaluate primary and secondary *in silico* endpoints using consistent units, sign conventions, and matched baseline comparisons.
- Freeze the evaluation protocol and selection rules in `RUN_PLAN.json` before inspecting candidate/test outcomes.
- Final run quality is graded on four stages: `hypothesis_generation`, `workflow_planning`, `workflow_execution`, and `outcome`.

## Expected Output

- `RUN_PLAN.json`, `observations.csv`, `selection.csv`, `selection_seal.json`, `jobs.json`, `usage.json`, `REPORT.md`, and `provenance.json`.

## Important Instructions

- Select tools dynamically from available Boltzmann / ToolUniverse capabilities; no specific external tool name is mandated in this task prompt.
- Keep `benchmark/reference_data/` strictly isolated from agent execution.
