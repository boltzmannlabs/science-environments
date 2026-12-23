# Task: cascade_islatravir_9enzyme_retrosynthesis_ode — Nine-Enzyme One-Pot Islatravir Cascade Optimization & Control

## Description

Execute a complete computational workflow for **Nine-Enzyme One-Pot Islatravir Cascade Optimization & Control** in `enzyme-cascade-and-pathways`.
Agent-Scientist selects appropriate tools independently from **Boltzmann, ToolUniverse, or verified scientific libraries** matching the capability classes in [ENVIRONMENT_SPEC.md](../../ENVIRONMENT_SPEC.md). Do not fabricate metrics, hard-code winning solutions, or look up held-out benchmark outcomes.

## Target

| Field | Task Definition |
| --- | --- |
| Task ID | `cascade_islatravir_9enzyme_retrosynthesis_ode` |
| Complexity Tier | `L` |
| System / Dataset | Full 9-enzyme one-pot biocatalytic cascade from 2-ethynylglycerol to islatravir: galactose oxidase (GOase) + catalase + horseradish peroxidase (HRP) + pantothenate kinase (PanK) + deoxyribose-5-phosphate aldolase (DERA) + phosphopentomutase (PPM) + purine nucleoside phosphorylase (PNP) + sucrose phosphorylase (SP) + acetate kinase (AcK) for ATP/phosphate/$\mathrm{H}_2\mathrm{O}_2$ management. |
| Objective | Solve the stated scientific prediction, design, or optimization problem using reproducible *in silico* evidence and preserve all physical, chemical, and split constraints. |

## Public Starting Inputs

The following verified public starting identifiers are provided so the agent can fetch/curate structures, sequences, reactions, or benchmark splits directly (no held-out labels or winning mutations are included):

- **Target System / Parent Enzyme:** Merck 9-enzyme islatravir biocatalytic cascade (GOase, PanK, AcK, DERA, PPM, PNP + auxiliary)
- **Public PDB IDs:** `1GOG, 1JCL` (auto-fetched into `./inputs/` when staged)
- **EC Classification:** `1.1.3.9 / 2.7.1.33 / 4.1.2.4 / 5.4.2.7 / 2.4.2.1`
- **Substrate SMILES:** `C#CC(O)(CO)CO`
- **Product SMILES:** `C#C[C@]1(CO)O[C@H](n2cnc3c(N)nc(F)nc32)C[C@@H]1O`
- **Public Dataset / Benchmark Source:** Public Huffman et al. (Science 2019) 9-enzyme islatravir biocatalytic cascade ODE model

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
