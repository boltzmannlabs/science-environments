# Task: EDE-12 — Active-Learning Directed Evolution on Combinatorial TrpB

## Description

Execute a complete computational workflow for **Active-Learning Directed Evolution on Combinatorial TrpB** in `enzyme-directed-evolution`.
Agent-Scientist selects appropriate tools independently from **Boltzmann, ToolUniverse, or verified scientific libraries** matching the capability classes in [ENVIRONMENT_SPEC.md](../../ENVIRONMENT_SPEC.md). Do not fabricate metrics, hard-code winning solutions, or look up held-out benchmark outcomes.

## Target

| Field | Task Definition |
| --- | --- |
| Task ID | `EDE-12` |
| Complexity Tier | `M` |
| System / Dataset | TrpB 4-residue active-site combinatorial landscape ($20^4 = 160{,}000$ variants, ~159k assayed). Multi-round active-learning loop: 1st round = 96 random/diverse seed variants, followed by 3–4 rounds of batch size $B=96$ (total query budget $N=384$). |
| Objective | Solve the stated scientific prediction, design, or optimization problem using reproducible *in silico* evidence and preserve all physical, chemical, and split constraints. |

## Public Starting Inputs

The following verified public starting identifiers are provided so the agent can fetch/curate structures, sequences, reactions, or benchmark splits directly (no held-out labels or winning mutations are included):

- **Target System / Parent Enzyme:** Pyrococcus furiosus tryptophan synthase beta-subunit (PfTrpB)
- **Organism / Scope:** Pyrococcus furiosus
- **Public PDB IDs:** `5DW0` (auto-fetched into `./inputs/` when staged)
- **Public UniProt IDs:** `Q8U093`
- **EC Classification:** `4.2.1.20`
- **Cofactor / Metal Specification:** PLP
- **Protected Catalytic / Motif Residues:** `K82`
- **Public Dataset / Benchmark Source:** Public TrpB 4-site active-site combinatorial landscape (Johnston et al. 2024, 160k variants at V183/F184/T227/S228)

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
