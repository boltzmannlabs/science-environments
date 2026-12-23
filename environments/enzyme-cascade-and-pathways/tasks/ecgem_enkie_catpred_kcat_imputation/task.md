# Task: ecgem_enkie_catpred_kcat_imputation — Uncertainty-Aware $k_{cat}$/$K_m$/$K_i$ Parameterization for ecGEMs

## Description

Execute a complete computational workflow for **Uncertainty-Aware $k_{cat}$/$K_m$/$K_i$ Parameterization for ecGEMs** in `enzyme-cascade-and-pathways`.
Agent-Scientist selects appropriate tools independently from **Boltzmann, ToolUniverse, or verified scientific libraries** matching the capability classes in [ENVIRONMENT_SPEC.md](../../ENVIRONMENT_SPEC.md). Do not fabricate metrics, hard-code winning solutions, or look up held-out benchmark outcomes.

## Target

| Field | Task Definition |
| --- | --- |
| Task ID | `ecgem_enkie_catpred_kcat_imputation` |
| Complexity Tier | `S` |
| System / Dataset | Automated kinetic parameter ($k_{cat}$, $K_m$, $K_i$) imputation and uncertainty quantification across EC-annotated reactions in `iML1515` (*E. coli*) or `Yeast8` (*S. cerevisiae*) prior to ecGEM construction. |
| Objective | Solve the stated scientific prediction, design, or optimization problem using reproducible *in silico* evidence and preserve all physical, chemical, and split constraints. |

## Public Starting Inputs

The following verified public starting identifiers are provided so the agent can fetch/curate structures, sequences, reactions, or benchmark splits directly (no held-out labels or winning mutations are included):

- **Target System / Parent Enzyme:** Escherichia coli iML1515 / core GEM kinetic parameter (kcat/Km) imputation
- **Public PDB IDs:** `1EMD` (auto-fetched into `./inputs/` when staged)
- **EC Classification:** `Central carbon EC 1-6`
- **Public Dataset / Benchmark Source:** Public BiGG E. coli iML1515 / e_coli_core GEM + BRENDA/SABIO-RK kcat/Km priors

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
