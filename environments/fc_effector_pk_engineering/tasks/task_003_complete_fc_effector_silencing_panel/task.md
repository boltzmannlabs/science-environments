# Task: task_003_complete_fc_effector_silencing_panel

**Complete Fc Effector Silencing Benchmark (LALA, LALA-PG, STR)**

## Description

Evaluate and design effector-silent IgG1 Fc variants that abolish binding across all activating FcγRs (FcγRI, IIA, IIIA) and C1q while preserving wild-type-like FcRn binding, CH2 thermostability and low immunogenicity.

## Target

**Target:** Human FcγRI (CD64), FcγRIIA/IIB (CD32a/b), FcγRIIIA (CD16a), C1q (Abolish) & Human FcRn (Preserve)\
**Reference Construct:** Human IgG1 Fc WT, LALA (L234A/L235A), LALA-PG (L234A/L235A/P329G), STR (L234S/L235T/G236R)\
**Reference Complexes:** [PDB 4W4O](https://www.rcsb.org/structure/4W4O) (Fc–FcγRI) & [PDB 4N0U](https://www.rcsb.org/structure/4N0U) (Fc–FcRn)\
**Antibody Format:** Human IgG1 Fc (EU 232–447)\
**Objective:** Completely abolish FcγR and C1q effector binding while preserving FcRn recycling and CH2 stability

## Starting Inputs

- Load WT IgG1 Fc plus LALA, LALA-PG, STR and N297G control sequences/structures.

## Design Constraints

- Evaluate FcγRI (high-affinity receptor, hardest to silence completely) separately from low-affinity FcγRs.
- Screen all engineered lower-hinge/CH2 sequences for newly created MHC-II T-cell epitopes.

## Evaluation Metrics

| Criterion | Measurements and Evidence | Evaluation Rule |
| --- | --- | --- |
| Silencing completeness | Loss of interface binding across FcγRI, IIA, IIB, IIIA, C1q | Compared against LALA-PG and STR. |
| Preservation | FcRn pH 6.0 binding retention + CH2 folding ddG + MHC-II risk | Must not sacrifice PK or stability. |

Source references: Schlothauer et al. (*PEDS* 2016) LALA-PG; Wilkinson et al. (*PLOS ONE* 2021) STR; Irvine et al. *FcGPT* (bioRxiv 2025/2026).

Computational reference: [task-specific benchmark](../../benchmark/definitions/task_003_complete_fc_effector_silencing_panel/reference.md).

## Expected Output

**Format:** `fc_engineering_bundle`\
**Directory after execution:** `results/task_003_complete_fc_effector_silencing_panel/<run_id>/`

- `run.json`: scientific configuration, input identities, tools, parameters and artifact paths.
- `report.md`: performed methods, calculated findings, comparison scope, limitations and artifact links.
- `candidates.csv`: complete candidate or record inventory with stable IDs and evaluation status.
- `shortlist.csv`: selected candidates or decisions with ranks and declared selection rule.
- `metrics.csv`: calculated measurements with metric definitions, units and evaluated population.
- `benchmark_comparison.csv`: paper-reported reference values and newly calculated values in separately scoped records.
- `provenance.json`: SHA-256 checksums for all produced artifacts linked to `task_id` and `run_id`.
- `raw/` and `structures/`: native tool outputs and predicted structures when structural methods are used.

For a completed run, retain methods and prepared inputs under `runs/task_003_complete_fc_effector_silencing_panel/<run_id>/` and configuration under `config/tasks/task_003_complete_fc_effector_silencing_panel/<run_id>.json`, following the [environment specification](../../ENVIRONMENT_SPEC.md).

## Important Instructions

- Note that LALA alone retains residual FcγRI binding in some contexts; LALA-PG and STR serve as stricter silencing baselines.

## Repository traceability

- task_id: `task_003_complete_fc_effector_silencing_panel`
- Environment: `fc_effector_pk_engineering`
- [Benchmark reference](../../benchmark/definitions/task_003_complete_fc_effector_silencing_panel/reference.md)
- [Execution records](../../runs/task_003_complete_fc_effector_silencing_panel/)
