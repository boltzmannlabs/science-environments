# Task: task_004_fcgpt_8_receptor_programmable_profile_design

**FcGPT 8-Receptor Programmable Fc Profile Generation**

## Description

Given target 8-receptor binding profiles across human FcγRI, FcγRIIA-H/R, FcγRIIB, FcγRIIIA-V/F, FcγRIIIB and FcRn, design or rank synthetic IgG1 Fc variants that satisfy exact multi-receptor bind/no-bind constraints.

## Target

**Domain Context:** Programmable multi-objective Fc receptor engineering\
**Evaluated Property / Endpoint:** 8-receptor profile match accuracy (F1 / exact-profile match)\
**Molecular Format:** Human IgG1 Fc domain\
**Primary Reference / Dataset:** FcGPT 8-receptor deep mutational learning atlas (>400M yeast-displayed variants, ETH Zürich 2025/2026)\
**Objective:** Multi-objective sequence generation and multi-label binding prediction across 8 Fc receptors

## Starting Inputs

- Load target 8-receptor binary/continuous profiles and permitted Fc mutational positions (EU numbering).

## Design Constraints

- Enforce declared mutation budget and sequence-diversity checks across generated candidates.
- Evaluate each of the 8 receptor channels separately before computing exact-profile match.

## Evaluation Metrics

| Criterion | Measurements and Evidence | Evaluation Rule |
| --- | --- | --- |
| Per-receptor accuracy | AUROC / Spearman rho across all 8 Fc receptors | Evaluated on held-out Fc variants. |
| Profile satisfaction | Exact 8-receptor match rate & Hamming distance | Measures multi-objective controllability. |

Source references: Irvine, Stamkopoulos, Bikias, ..., Reddy (ETH Zürich, bioRxiv 2025/2026), *FcGPT*.

Computational reference: [task-specific benchmark](../../benchmark/definitions/task_004_fcgpt_8_receptor_programmable_profile_design/reference.md).

## Expected Output

**Format:** `fc_engineering_bundle`\
**Directory after execution:** `results/task_004_fcgpt_8_receptor_programmable_profile_design/<run_id>/`

- `run.json`: scientific configuration, input identities, tools, parameters and artifact paths.
- `report.md`: performed methods, calculated findings, comparison scope, limitations and artifact links.
- `candidates.csv`: complete candidate or record inventory with stable IDs and evaluation status.
- `shortlist.csv`: selected candidates or decisions with ranks and declared selection rule.
- `metrics.csv`: calculated measurements with metric definitions, units and evaluated population.
- `benchmark_comparison.csv`: paper-reported reference values and newly calculated values in separately scoped records.
- `provenance.json`: SHA-256 checksums for all produced artifacts linked to `task_id` and `run_id`.
- `raw/` and `structures/`: native tool outputs and predicted structures when structural methods are used.

For a completed run, retain methods and prepared inputs under `runs/task_004_fcgpt_8_receptor_programmable_profile_design/<run_id>/` and configuration under `config/tasks/task_004_fcgpt_8_receptor_programmable_profile_design/<run_id>.json`, following the [environment specification](../../ENVIRONMENT_SPEC.md).

## Important Instructions

- Keep yeast-display aglycosylated vs. mammalian glycosylated receptor binding contexts explicitly labeled.

## Repository traceability

- task_id: `task_004_fcgpt_8_receptor_programmable_profile_design`
- Environment: `fc_effector_pk_engineering`
- [Benchmark reference](../../benchmark/definitions/task_004_fcgpt_8_receptor_programmable_profile_design/reference.md)
- [Execution records](../../runs/task_004_fcgpt_8_receptor_programmable_profile_design/)
