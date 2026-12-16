# Task: cascade_kred_gdh_microreactor_ode — Continuous-Flow Immobilized KRED–GDH NADPH-Regeneration Cascade

## Description

Execute a complete computational workflow for **Continuous-Flow Immobilized KRED–GDH NADPH-Regeneration Cascade** in `enzyme-cascade-and-pathways`.
Agent-Scientist selects appropriate tools independently from **Boltzmann, ToolUniverse, or verified scientific libraries** matching the capability classes in [ENVIRONMENT_SPEC.md](../../ENVIRONMENT_SPEC.md). Do not fabricate metrics, hard-code winning solutions, or look up held-out benchmark outcomes.

## Target

| Field | Task Definition |
| --- | --- |
| Task ID | `cascade_kred_gdh_microreactor_ode` |
| Complexity Tier | `S` |
| System / Dataset | Continuous-flow plug-flow microreactor containing immobilized stereoselective ketoreductase (`Gre2`) coupled with glucose dehydrogenase (`GDH`) for in situ NADPH regeneration from glucose. |
| Objective | Solve the stated scientific prediction, design, or optimization problem using reproducible *in silico* evidence and preserve all physical, chemical, and split constraints. |

## Public Starting Inputs

The following verified public starting identifiers are provided so the agent can fetch/curate structures, sequences, reactions, or benchmark splits directly (no held-out labels or winning mutations are included):

- **Target System / Parent Enzyme:** Saccharomyces cerevisiae Gre2 ketoreductase + Bacillus megaterium glucose dehydrogenase (GDH)
- **Public PDB IDs:** `4PVC, 1GCO` (auto-fetched into `./inputs/` when staged)
- **Public UniProt IDs:** `Q12068, P10528`
- **EC Classification:** `1.1.1.283 / 1.1.1.47`
- **Cofactor / Metal Specification:** NADPH/NADP+
- **Substrate SMILES:** `CC(=O)c1ccccc1`
- **Public Dataset / Benchmark Source:** Public immobilized Gre2-GDH continuous-flow microreactor plug-flow ODE cascade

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
