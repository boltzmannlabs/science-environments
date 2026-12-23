# Task: cascade_molnupiravir_rk_kinase_ode — Molnupiravir Ribosyl-1-Kinase & Phosphate-Recycling ODE Cascade

## Description

Execute a complete computational workflow for **Molnupiravir Ribosyl-1-Kinase & Phosphate-Recycling ODE Cascade** in `enzyme-cascade-and-pathways`.
Agent-Scientist selects appropriate tools independently from **Boltzmann, ToolUniverse, or verified scientific libraries** matching the capability classes in [ENVIRONMENT_SPEC.md](../../ENVIRONMENT_SPEC.md). Do not fabricate metrics, hard-code winning solutions, or look up held-out benchmark outcomes.

## Target

| Field | Task Definition |
| --- | --- |
| Task ID | `cascade_molnupiravir_rk_kinase_ode` |
| Complexity Tier | `S` |
| System / Dataset | 3-enzyme + cofactor-recycling in vitro cascade (engineered ribosyl-1-kinase + uridine phosphorylase + pyruvate oxidase / acetate kinase ATP- & phosphate-recycling module) converting 5-isobutyryl-D-ribose and uracil/N4-hydroxycytidine to molnupiravir intermediate. |
| Objective | Solve the stated scientific prediction, design, or optimization problem using reproducible *in silico* evidence and preserve all physical, chemical, and split constraints. |

## Public Starting Inputs

The following verified public starting identifiers are provided so the agent can fetch/curate structures, sequences, reactions, or benchmark splits directly (no held-out labels or winning mutations are included):

- **Target System / Parent Enzyme:** Engineered ribosyl-1-kinase (MTRK) + uridine phosphorylase (UP) + pyruvate oxidase/acetate kinase
- **Public PDB IDs:** `1K9Y, 1RXC` (auto-fetched into `./inputs/` when staged)
- **EC Classification:** `2.7.1.100 / 2.4.2.3 / 2.7.2.1`
- **Cofactor / Metal Specification:** ATP/ADP, Pi
- **Substrate SMILES:** `OC[C@H]1O[C@@H](O)[C@H](O)[C@@H]1O`
- **Public Dataset / Benchmark Source:** Public McIntosh et al. (ACS Cent. Sci. 2021) 3-enzyme molnupiravir ribosylation ODE cascade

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
