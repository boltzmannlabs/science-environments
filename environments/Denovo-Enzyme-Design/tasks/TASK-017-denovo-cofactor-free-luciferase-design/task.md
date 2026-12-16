# Task: TASK-017 — End-to-End De Novo Cofactor-Free Luciferase Design (DTZ)

## Description

Execute a complete computational workflow for **End-to-End De Novo Cofactor-Free Luciferase Design (DTZ)** in `Denovo-Enzyme-Design`.
Agent-Scientist selects appropriate tools independently from **Boltzmann, ToolUniverse, or verified scientific libraries** matching the capability classes in [ENVIRONMENT_SPEC.md](../../ENVIRONMENT_SPEC.md). Do not fabricate metrics, hard-code winning solutions, or look up held-out benchmark outcomes.

## Target

| Field | Task Definition |
| --- | --- |
| Task ID | `TASK-017` |
| Complexity Tier | `L` |
| System / Dataset | Cofactor-free diphenylterazine (DTZ) oxidative chemiluminescence in NTF2-like / an appropriate computational tool pockets. |
| Objective | Solve the stated scientific prediction, design, or optimization problem using reproducible *in silico* evidence and preserve all physical, chemical, and split constraints. |

## Public Starting Inputs

The following verified public starting identifiers are provided so the agent can fetch/curate structures, sequences, reactions, or benchmark splits directly (no held-out labels or winning mutations are included):

- **Target System / Parent Enzyme:** De novo cofactor-free diphenylterazine (DTZ) luciferase (LuxSit-i / NTF2 scaffold)
- **Organism / Scope:** De novo (NTF2-like scaffold)
- **Public PDB IDs:** `7QXR` (auto-fetched into `./inputs/` when staged)
- **EC Classification:** `1.13.12.-`
- **Assembly Mode:** `monomer`
- **Cofactor / Metal Specification:** none (cofactor-free O2-dependent chemiluminescence)
- **Substrate SMILES:** `O=c1c(Cc2ccccc2)nc2cc(-c3ccccc3)cnc2n1`
- **Protected Catalytic / Motif Residues:** `R98`
- **Public Dataset / Benchmark Source:** Public NTF2-like de novo luciferase template (7QXR) + diphenylterazine (DTZ) substrate SMILES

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
