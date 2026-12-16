# Task: TASK-016 — End-to-End De Novo Zinc Metallohydrolase Design

## Description

Execute a complete computational workflow for **End-to-End De Novo Zinc Metallohydrolase Design** in `Denovo-Enzyme-Design`.
Agent-Scientist selects appropriate tools independently from **Boltzmann, ToolUniverse, or verified scientific libraries** matching the capability classes in [ENVIRONMENT_SPEC.md](../../ENVIRONMENT_SPEC.md). Do not fabricate metrics, hard-code winning solutions, or look up held-out benchmark outcomes.

## Target

| Field | Task Definition |
| --- | --- |
| Task ID | `TASK-016` |
| Complexity Tier | `L` |
| System / Dataset | Tetrahedral `Zn(II)-(His)_3-OH_2` metalloesterase / metallohydrolase DFT theozyme (4-MU ester/amide hydrolysis). |
| Objective | Solve the stated scientific prediction, design, or optimization problem using reproducible *in silico* evidence and preserve all physical, chemical, and split constraints. |

## Public Starting Inputs

The following verified public starting identifiers are provided so the agent can fetch/curate structures, sequences, reactions, or benchmark splits directly (no held-out labels or winning mutations are included):

- **Target System / Parent Enzyme:** De novo tetrahedral Zn(II)-(His)3-OH2 metallohydrolase (carbonic anhydrase / MID1sc10 motif)
- **Organism / Scope:** De novo (metalloprotein Zn(II) extension)
- **Public PDB IDs:** `2CBA` (auto-fetched into `./inputs/` when staged)
- **Public UniProt IDs:** `P00918`
- **EC Classification:** `3.1.1.-`
- **Assembly Mode:** `monomer`
- **Cofactor / Metal Specification:** Zn(II) coordinated by His94-His96-His119 + catalytic water [explicit metalloprotein extension]
- **Substrate SMILES:** `Cc1cc(=O)oc2cc(OC(C)=O)ccc12`
- **Product SMILES:** `Cc1cc(=O)oc2cc(O)ccc12.CC(=O)O`
- **Protected Catalytic / Motif Residues:** `H94, H96, H119, T199`
- **Public Dataset / Benchmark Source:** Public tetrahedral Zn(II)-(His)3 motif from hCAII (2CBA) + 4-methylumbelliferyl acetate hydrolysis (explicit Zn(II) cofactor extension)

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
