# Task: efr_reactzyme_time_and_enzyme_ood — ReactZyme Time-Split & Enzyme-Similarity OOD Retrieval

## Description

Execute a complete computational workflow for **ReactZyme Time-Split & Enzyme-Similarity OOD Retrieval** in `enzyme-function-and-retrosynthesis`.
Agent-Scientist selects appropriate tools independently from **Boltzmann, ToolUniverse, or verified scientific libraries** matching the capability classes in [ENVIRONMENT_SPEC.md](../../ENVIRONMENT_SPEC.md). Do not fabricate metrics, hard-code winning solutions, or look up held-out benchmark outcomes.

## Target

| Field | Task Definition |
| --- | --- |
| Task ID | `efr_reactzyme_time_and_enzyme_ood` |
| Complexity Tier | `S` |
| System / Dataset | See task specification |
| Objective | Solve the stated scientific prediction, design, or optimization problem using reproducible *in silico* evidence and preserve all physical, chemical, and split constraints. |

## Public Starting Inputs

The following verified public starting identifiers are provided so the agent can fetch/curate structures, sequences, reactions, or benchmark splits directly (no held-out labels or winning mutations are included):

- **Target System / Parent Enzyme:** ReactZyme temporal & enzyme-cluster OOD enzyme-reaction retrieval
- **Public PDB IDs:** `1BTL, 1VA4` (auto-fetched into `./inputs/` when staged)
- **Public UniProt IDs:** `P62593, P22862`
- **EC Classification:** `Multi-class EC`
- **Reaction SMILES:** `CC(=O)Oc1ccc([N+](=O)[O-])cc1.O>>CC(=O)O.O=[N+]([O-])c1ccc(O)cc1`
- **Public Dataset / Benchmark Source:** Public ReactZyme time-split & enzyme-OOD enzyme-reaction matching benchmark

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
