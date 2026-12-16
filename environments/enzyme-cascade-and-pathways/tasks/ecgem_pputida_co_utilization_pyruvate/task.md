# Task: ecgem_pputida_co_utilization_pyruvate — *Pseudomonas putida* ecGEM Glucose/Cellobiose Co-Utilization & Pyruvate Overproduction

## Description

Execute a complete computational workflow for ***Pseudomonas putida* ecGEM Glucose/Cellobiose Co-Utilization & Pyruvate Overproduction** in `enzyme-cascade-and-pathways`.
Agent-Scientist selects appropriate tools independently from **Boltzmann, ToolUniverse, or verified scientific libraries** matching the capability classes in [ENVIRONMENT_SPEC.md](../../ENVIRONMENT_SPEC.md). Do not fabricate metrics, hard-code winning solutions, or look up held-out benchmark outcomes.

## Target

| Field | Task Definition |
| --- | --- |
| Task ID | `ecgem_pputida_co_utilization_pyruvate` |
| Complexity Tier | `M` |
| System / Dataset | Protein/enzyme-constrained *Pseudomonas putida* KT2440 GEM simulating simultaneous glucose + cellobiose co-utilization (via heterologous $\beta$-glucosidase / phosphorolytic module) and aerobic pyruvate overflow. |
| Objective | Solve the stated scientific prediction, design, or optimization problem using reproducible *in silico* evidence and preserve all physical, chemical, and split constraints. |

## Public Starting Inputs

The following verified public starting identifiers are provided so the agent can fetch/curate structures, sequences, reactions, or benchmark splits directly (no held-out labels or winning mutations are included):

- **Target System / Parent Enzyme:** Pseudomonas putida KT2440 iJN1463 glucose + cellobiose co-utilization ecGEM
- **Public PDB IDs:** `1GNX` (auto-fetched into `./inputs/` when staged)
- **EC Classification:** `3.2.1.21 / 1.1.1.49`
- **Public Dataset / Benchmark Source:** Public BiGG P. putida KT2440 iJN1463 enzyme-constrained GEM for glucose + cellobiose pyruvate production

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
