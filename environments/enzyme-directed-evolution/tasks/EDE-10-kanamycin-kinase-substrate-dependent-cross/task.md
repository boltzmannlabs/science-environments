# Task: EDE-10 — Kanamycin Kinase Substrate-Dependent Cross-Condition Generalization

## Description

Execute a complete computational workflow for **Kanamycin Kinase Substrate-Dependent Cross-Condition Generalization** in `enzyme-directed-evolution`.
Agent-Scientist selects appropriate tools independently from **Boltzmann, ToolUniverse, or verified scientific libraries** matching the capability classes in [ENVIRONMENT_SPEC.md](../../ENVIRONMENT_SPEC.md). Do not fabricate metrics, hard-code winning solutions, or look up held-out benchmark outcomes.

## Target

| Field | Task Definition |
| --- | --- |
| Task ID | `EDE-10` |
| Complexity Tier | `S` |
| System / Dataset | `KKA2_KLEPN_Melnikov_2014` (*Klebsiella pneumoniae* aminoglycoside 3'-phosphotransferase IIa) — ProteinGym 5-fold `contiguous` and `modulo` splits (testing positional generalization across kinase subdomains). |
| Objective | Solve the stated scientific prediction, design, or optimization problem using reproducible *in silico* evidence and preserve all physical, chemical, and split constraints. |

## Public Starting Inputs

The following verified public starting identifiers are provided so the agent can fetch/curate structures, sequences, reactions, or benchmark splits directly (no held-out labels or winning mutations are included):

- **Target System / Parent Enzyme:** Klebsiella pneumoniae aminoglycoside 3'-phosphotransferase IIa (APH(3')-IIa / KKA2)
- **Organism / Scope:** Klebsiella pneumoniae
- **Public PDB IDs:** `1ND4` (auto-fetched into `./inputs/` when staged)
- **Public UniProt IDs:** `P00552`
- **EC Classification:** `2.7.1.95`
- **Protected Catalytic / Motif Residues:** `D190, N195, D208`
- **Public Dataset / Benchmark Source:** ProteinGym DMS_substitutions: KKA2_KLEPN_Melnikov_2014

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
