# Task: task_007_car_binder_kinetics_ka_kd_ranking

**CAR Binder Kinetic (k_a / k_d) and Functional-Threshold Ranking**

## Description

Rank a mutational panel of CAR ectodomain variants against experimental binding kinetics and tonic-signaling/functional readouts (modeled on Barden et al. 2024), testing whether interface predictors capture the non-monotonic relationship between affinity, tonic signaling and CAR efficacy.

## Target

**Domain Context:** Quantitative CAR binder mutation ranking\
**Evaluated Property / Endpoint:** Signed Spearman rho against experimental affinity/kinetics and top-K identification of optimal functional-window variants\
**Molecular Format:** Mutational variant panel of a reference CAR binder\
**Primary Reference / Dataset:** Barden et al. (*JITC* 2024, doi:10.1136/jitc-2024-010208) + NbBench VHH affinity regression subsets\
**Objective:** Evaluate predictive ranking of CAR binder mutants across affinity and tonic-signaling axes

## Starting Inputs

- Load reference CAR binder–antigen complex and supplied mutant sequence panel with concealed experimental labels.

## Design Constraints

- Freeze all predicted scores before exposing experimental labels.
- Separate binding-affinity ranking from functional CAR efficacy ranking (since ultra-high affinity may be suboptimal).

## Evaluation Metrics

| Criterion | Measurements and Evidence | Evaluation Rule |
| --- | --- | --- |
| Affinity ranking | Signed Spearman rho and Pearson r vs. measured log(K_D) | Standard regression/ranking benchmark. |
| Optimal-zone recall | Recall@top-10 for variants inside the experimental optimal functional window | Tests non-monotonic CAR selection. |

Source references: Barden et al., *JITC* (2024, doi:10.1136/jitc-2024-010208); *NbBench* (arXiv 2024–2025).

Computational reference: [task-specific benchmark](../../benchmark/definitions/task_007_car_binder_kinetics_ka_kd_ranking/reference.md).

## Expected Output

**Format:** `car_binder_bundle`\
**Directory after execution:** `results/task_007_car_binder_kinetics_ka_kd_ranking/<run_id>/`

- `run.json`: scientific configuration, input identities, tools, parameters and artifact paths.
- `report.md`: performed methods, calculated findings, comparison scope, limitations and artifact links.
- `candidates.csv`: complete candidate or record inventory with stable IDs and evaluation status.
- `shortlist.csv`: selected candidates or decisions with ranks and declared selection rule.
- `metrics.csv`: calculated measurements with metric definitions, units and evaluated population.
- `benchmark_comparison.csv`: paper-reported reference values and newly calculated values in separately scoped records.
- `provenance.json`: SHA-256 checksums for all produced artifacts linked to `task_id` and `run_id`.
- `raw/` and `structures/`: native tool outputs and predicted structures when structural methods are used.

For a completed run, retain methods and prepared inputs under `runs/task_007_car_binder_kinetics_ka_kd_ranking/<run_id>/` and configuration under `config/tasks/task_007_car_binder_kinetics_ka_kd_ranking/<run_id>.json`, following the [environment specification](../../ENVIRONMENT_SPEC.md).

## Important Instructions

- Do not assume monotonic higher-affinity = better CAR activity.

## Repository traceability

- task_id: `task_007_car_binder_kinetics_ka_kd_ranking`
- Environment: `car_t_binder_design`
- [Benchmark reference](../../benchmark/definitions/task_007_car_binder_kinetics_ka_kd_ranking/reference.md)
- [Execution records](../../runs/task_007_car_binder_kinetics_ka_kd_ranking/)
