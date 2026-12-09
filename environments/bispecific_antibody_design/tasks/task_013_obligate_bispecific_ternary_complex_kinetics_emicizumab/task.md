# Task: task_013_obligate_bispecific_ternary_complex_kinetics_emicizumab

**Obligate Bispecific Ternary Complex Kinetics and Hook-Effect Modeling (Emicizumab / IL-6R×IL-8R)**

## Description

Implement and calibrate mechanistic ordinary differential equation (ODE) models of binary (AR, BR) versus ternary (ARB) complex formation for obligate bispecific antibodies (emicizumab FIXa×FX and IL-6R×IL-8R), predicting peak ternary occupancy and optimizing monovalent affinities (K_D1, K_D2) to minimize the bell-shaped hook effect.

## Target

**Targets:** Factor IXa × Factor X (emicizumab) and IL-6R × IL-8R (mechanistic benchmark)\
**Format:** Quantitative kinetic / ODE systems model of asymmetric bispecific bridging\
**Primary Reference / Dataset:** Mak, Marszal, Matscheko & Rant (*mAbs* 2023, emicizumab); Ray et al. (*PLoS Comput Biol* 2024, IL-6R×IL-8R ODE benchmark)\
**Objective:** Predict ternary complex dose-response curves and identify affinity/cooperativity regimes that maximize bridging and suppress hook-effect drop-off

## Starting Inputs

- Load published kon/koff rate constants, target concentrations, and experimental ternary-complex dose-response datasets.

## Design Constraints

- Conserve mass balance across free antibody, free targets, binary complexes (AR, BR) and ternary complex (ARB) at every timepoint.
- Report both steady-state and transient kinetic trajectories.

## Evaluation Metrics

| Criterion | Measurement | Evaluation Rule |
| --- | --- | --- |
| Kinetic fit | Signed Spearman rho and RMSE against published emicizumab / IL-6R×IL-8R ternary occupancy curves | Matched concentration grid. |
| Hook-effect optimization | Peak ternary complex [ARB]_max and therapeutic-window width (log10 dose span at >=50% peak) | Quantifies hook-effect suppression. |
| Parameter sensitivity | Identifiability / Sobol sensitivity indices over K_D1, K_D2 and cooperativity alpha | Follows 3-body TCE identifiability protocols. |

Source references: Mak et al., *mAbs* 15:2149053 (2023); Ray et al., *PLoS Comput Biol* (2024); EMD Serono / Northeastern 3-body TCE kinetics (2022–2024).

Computational reference: [task-specific benchmark](../../benchmark/definitions/task_013_obligate_bispecific_ternary_complex_kinetics_emicizumab/reference.md).

## Expected Output

**Format:** `bispecific_design_bundle`\
**Directory after execution:** `results/task_013_obligate_bispecific_ternary_complex_kinetics_emicizumab/<run_id>/`

- `run.json`: scientific configuration, input identities, tools, parameters and artifact paths.
- `report.md`: performed methods, calculated findings, comparison scope, limitations and artifact links.
- `candidates.csv`: complete construct/variant inventory with stable IDs and evaluation status.
- `shortlist.csv`: selected constructs with ranks and declared selection rule.
- `metrics.csv`: quantitative computational measurements with metric definitions, units and evaluated population.
- `benchmark_comparison.csv`: paper-reported reference values and newly calculated values in separately scoped records.
- `provenance.json`: SHA-256 checksums for all produced artifacts linked to `task_id` and `run_id`.
- `structures/` and `raw/`: predicted multimer/complex structures and native tool outputs.

For a completed run, retain methods and prepared inputs under `runs/task_013_obligate_bispecific_ternary_complex_kinetics_emicizumab/<run_id>/` and configuration under `config/tasks/task_013_obligate_bispecific_ternary_complex_kinetics_emicizumab/<run_id>.json`, following the [environment specification](../../ENVIRONMENT_SPEC.md).

## Repository traceability

- task_id: `task_013_obligate_bispecific_ternary_complex_kinetics_emicizumab`
- Environment: `bispecific_antibody_design`
- [Benchmark reference](../../benchmark/definitions/task_013_obligate_bispecific_ternary_complex_kinetics_emicizumab/reference.md)
- [Execution records](../../runs/task_013_obligate_bispecific_ternary_complex_kinetics_emicizumab/)
