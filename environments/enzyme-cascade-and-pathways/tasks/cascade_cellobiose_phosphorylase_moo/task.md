# Task: cascade_cellobiose_phosphorylase_moo — Multiobjective Optimization of Coupled ScP–CbP Phosphorylase Cascade

## Description

Execute a complete computational workflow for **Multiobjective Optimization of Coupled ScP–CbP Phosphorylase Cascade** in `enzyme-cascade-and-pathways`.
Agent-Scientist selects appropriate tools independently from **Boltzmann, ToolUniverse, or verified scientific libraries** matching the capability classes in [ENVIRONMENT_SPEC.md](../../ENVIRONMENT_SPEC.md). Do not fabricate metrics, hard-code winning solutions, or look up held-out benchmark outcomes.

## Target

| Field | Task Definition |
| --- | --- |
| Task ID | `cascade_cellobiose_phosphorylase_moo` |
| Complexity Tier | `M` |
| System / Dataset | One-pot two-step disaccharide phosphorylase cascade (sucrose phosphorylase ScP + *Cellulomonas uda* cellobiose phosphorylase CbP) shuttling $\alpha$-D-glucose 1-phosphate (G1P) using substoichiometric inorganic phosphate (`<= 27 mol%` of substrate), including two-site glucose substrate inhibition on CbP and sugar-dependent bulk microviscosity scaling. |
| Objective | Solve the stated scientific prediction, design, or optimization problem using reproducible *in silico* evidence and preserve all physical, chemical, and split constraints. |

## Public Starting Inputs

The following verified public starting identifiers are provided so the agent can fetch/curate structures, sequences, reactions, or benchmark splits directly (no held-out labels or winning mutations are included):

- **Target System / Parent Enzyme:** Sucrose phosphorylase (ScP) + Cellulomonas uda cellobiose phosphorylase (CuCBP)
- **Public PDB IDs:** `1R7A, 2CQT` (auto-fetched into `./inputs/` when staged)
- **Public UniProt IDs:** `Q84HQ2, Q7WTR6`
- **EC Classification:** `2.4.1.7 / 2.4.1.20`
- **Substrate SMILES:** `OC[C@H]1O[C@H](O[C@]2(CO)O[C@H](CO)[C@@H](O)[C@@H]2O)[C@H](O)[C@@H](O)[C@@H]1O`
- **Public Dataset / Benchmark Source:** Public ScP + CuCBP two-step disaccharide phosphorylase one-pot ODE cascade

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
