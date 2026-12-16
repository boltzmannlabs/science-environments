# Task: task_011_turnup_uncharacterized_enzyme_metric_bench — an appropriate computational tool Uncharacterized-Enzyme $k_{\text{cat}}$ Benchmarking

## Description

Execute a complete computational workflow for **an appropriate computational tool Uncharacterized-Enzyme $k_{\text{cat}}$ Benchmarking** in `enzyme-variant-optimization`.
Agent-Scientist selects appropriate tools independently from **Boltzmann, ToolUniverse, or verified scientific libraries** matching the capability classes in [ENVIRONMENT_SPEC.md](../../ENVIRONMENT_SPEC.md). Do not fabricate metrics, hard-code winning solutions, or look up held-out benchmark outcomes.

## Target

| Field | Task Definition |
| --- | --- |
| Task ID | `task_011_turnup_uncharacterized_enzyme_metric_bench` |
| Complexity Tier | `M` |
| System / Dataset | an appropriate computational tool reaction-fingerprint + ESM-1b $k_{\text{cat}}$ test split (kinetically uncharacterized enzyme–reaction pairs). |
| Objective | Solve the stated scientific prediction, design, or optimization problem using reproducible *in silico* evidence and preserve all physical, chemical, and split constraints. |

## Public Starting Inputs

The following verified public starting identifiers are provided so the agent can fetch/curate structures, sequences, reactions, or benchmark splits directly (no held-out labels or winning mutations are included):

- **Target System / Parent Enzyme:** Escherichia coli dihydrofolate reductase (ecDHFR) & uncharacterized EC panel
- **Organism / Scope:** Escherichia coli
- **Public PDB IDs:** `1RX2` (auto-fetched into `./inputs/` when staged)
- **Public UniProt IDs:** `P0ABQ4`
- **EC Classification:** `1.5.1.3`
- **Cofactor / Metal Specification:** NADPH
- **Substrate SMILES:** `Nc1nc(=O)c2c([nH]1)NCC(CNc1ccc(C(=O)N[C@@H](CCC(=O)O)C(=O)O)cc1)=N2`
- **Protected Catalytic / Motif Residues:** `D27, I5, M20`
- **Public Dataset / Benchmark Source:** Public BRENDA/SABIO-RK low-similarity kcat benchmark for uncharacterized enzymes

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
