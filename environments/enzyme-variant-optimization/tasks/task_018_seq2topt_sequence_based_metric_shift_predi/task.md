# Task: task_018_seq2topt_sequence_based_metric_shift_predi — an appropriate computational tool Sequence-Based $T_{\text{opt}}$ Shift Prediction

## Description

Execute a complete computational workflow for **an appropriate computational tool Sequence-Based $T_{\text{opt}}$ Shift Prediction** in `enzyme-variant-optimization`.
Agent-Scientist selects appropriate tools independently from **Boltzmann, ToolUniverse, or verified scientific libraries** matching the capability classes in [ENVIRONMENT_SPEC.md](../../ENVIRONMENT_SPEC.md). Do not fabricate metrics, hard-code winning solutions, or look up held-out benchmark outcomes.

## Target

| Field | Task Definition |
| --- | --- |
| Task ID | `task_018_seq2topt_sequence_based_metric_shift_predi` |
| Complexity Tier | `M` |
| System / Dataset | an appropriate computational tool curated enzyme $T_{\text{opt}}$ test split + mesophilic-to-thermophilic engineering pairs. |
| Objective | Solve the stated scientific prediction, design, or optimization problem using reproducible *in silico* evidence and preserve all physical, chemical, and split constraints. |

## Public Starting Inputs

The following verified public starting identifiers are provided so the agent can fetch/curate structures, sequences, reactions, or benchmark splits directly (no held-out labels or winning mutations are included):

- **Target System / Parent Enzyme:** Trichoderma reesei endo-1,4-beta-xylanase II (XynII)
- **Organism / Scope:** Trichoderma reesei
- **Public PDB IDs:** `1XYP` (auto-fetched into `./inputs/` when staged)
- **Public UniProt IDs:** `P36217`
- **EC Classification:** `3.2.1.8`
- **Substrate SMILES:** `OC1COC(O)C(O)C1O`
- **Protected Catalytic / Motif Residues:** `E86, E177`
- **Public Dataset / Benchmark Source:** Public BRENDA enzyme Topt test split + mesophilic XynII thermophilic engineering panel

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
