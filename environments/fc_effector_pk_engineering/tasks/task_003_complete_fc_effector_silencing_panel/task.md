# Task: task_003_complete_fc_effector_silencing_panel

**Complete Fc Effector Silencing Benchmark (LALA, LALA-PG, STR)**

## Description

Evaluate and design effector-silent IgG1 Fc variants that abolish binding across all activating FcγRs (FcγRI, IIA, IIIA) and C1q while preserving wild-type-like FcRn binding, CH2 thermostability and low immunogenicity.

## Target

**Domain Context:** Safety-critical Fc silencing for checkpoint blockers, TCEs and ADCs\
**Evaluated Property / Endpoint:** Abolition of FcγRI/IIA/IIIA/C1q binding + retention of FcRn & Tm\
**Molecular Format:** Human IgG1 Fc (EU 232–447)\
**Primary Reference / Dataset:** Classical silencing panels (LALA, LALA-PG, STR: L234S/L235T/G236R, N297A/G) + FcGPT silent cluster\
**Objective:** Eliminate residual FcγRI/C1q activity without destabilizing CH2 or introducing T-cell epitopes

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
