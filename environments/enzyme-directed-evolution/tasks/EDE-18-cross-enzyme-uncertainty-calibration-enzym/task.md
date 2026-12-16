# Task: EDE-18 — Cross-Enzyme Uncertainty Calibration & EnzymeML Standardization

## Description

Execute a complete computational workflow for **Cross-Enzyme Uncertainty Calibration & EnzymeML Standardization** in `enzyme-directed-evolution`.
Agent-Scientist selects appropriate tools independently from **Boltzmann, ToolUniverse, or verified scientific libraries** matching the capability classes in [ENVIRONMENT_SPEC.md](../../ENVIRONMENT_SPEC.md). Do not fabricate metrics, hard-code winning solutions, or look up held-out benchmark outcomes.

## Target

| Field | Task Definition |
| --- | --- |
| Task ID | `EDE-18` |
| Complexity Tier | `M` |
| System / Dataset | Multi-enzyme calibration suite spanning 4 ProteinGym enzyme assays (`BLAT_ECOLX_Stiffler_2015`, `AMIE_PSEAE_Wrenbeck_2017`, `TPMT_HUMAN_Matreyek_2018`, `NUD15_HUMAN_Suiter_2020`) on 5-fold splits, with standardized EnzymeML JSON/OMEX metadata export for top-20 selected variants per enzyme. |
| Objective | Solve the stated scientific prediction, design, or optimization problem using reproducible *in silico* evidence and preserve all physical, chemical, and split constraints. |

## Public Starting Inputs

The following verified public starting identifiers are provided so the agent can fetch/curate structures, sequences, reactions, or benchmark splits directly (no held-out labels or winning mutations are included):

- **Target System / Parent Enzyme:** Cross-enzyme 4-assay ProteinGym calibration suite (TEM-1, AmiE, DHFR, LGK)
- **Organism / Scope:** Multi-organism
- **Public PDB IDs:** `1BTL, 2UXY, 1RX2, 4ZFV` (auto-fetched into `./inputs/` when staged)
- **Public UniProt IDs:** `P62593, P11436, P0ABQ4, B3VI55`
- **Public Dataset / Benchmark Source:** ProteinGym 4-assay suite: BLAT_ECOLX_Stiffler_2015, AMIE_PSEAE_Wrenbeck_2017, DYR_ECOLI_Thompson_2020, LGK_LIPST_Klesmith_2015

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
