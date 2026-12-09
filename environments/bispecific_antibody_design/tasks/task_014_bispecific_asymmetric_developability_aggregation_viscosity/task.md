# Task: task_014_bispecific_asymmetric_developability_aggregation_viscosity

**Asymmetric Bispecific Developability: Dipole-Driven Viscosity and Aggregation Screening**

## Description

Predict aggregation propensity (T_agg / SEC monomer loss) and high-concentration viscosity (>=100 mg/mL) across clinical and preclinical bispecific antibodies by quantifying arm-to-arm charge asymmetry, molecular dipole moment, and juxtaposed hydrophobic/positive surface patches.

## Target

**Targets:** Clinical-stage and approved bispecific antibodies (Thera-SAbDab bsAb catalog)\
**Format:** Asymmetric IgG-like bsAbs, DVD-Igs, and IgG-scFv formats\
**Primary Reference / Dataset:** Thera-SAbDab bispecific catalog (OPIG) + 2023–2025 Developability-by-Design (DbD) biophysical profiling panels\
**Objective:** Detect emergent bispecific viscosity and aggregation liabilities that are absent in either parental mAb alone

## Starting Inputs

- Load paired bispecific sequences (Arm A + Arm B + format metadata) and experimental SEC/AC-SINS/viscosity labels.

## Design Constraints

- Compute descriptors on the assembled bispecific (both arms + format geometry), not just individual parental Fvs.
- Use format-stratified, sequence-cluster-grouped cross-validation.

## Evaluation Metrics

| Criterion | Measurement | Evaluation Rule |
| --- | --- | --- |
| Liability prediction | Signed Spearman rho and AUROC for high viscosity (>20 cP) and aggregation flags | Stratified by bsAb format. |
| Emergent asymmetry | Arm-A vs. Arm-B net charge difference (delta_q), dipole moment (Debye), and joint SAP/PSH | Tests whether asymmetry predicts bsAb-specific failures. |

Source references: Raybould et al., *Thera-SAbDab* (*NAR* 2020); Bispecific Developability-by-Design reviews & ML profiling studies (2023–2025).

Computational reference: [task-specific benchmark](../../benchmark/definitions/task_014_bispecific_asymmetric_developability_aggregation_viscosity/reference.md).

## Expected Output

**Format:** `bispecific_design_bundle`\
**Directory after execution:** `results/task_014_bispecific_asymmetric_developability_aggregation_viscosity/<run_id>/`

- `run.json`: scientific configuration, input identities, tools, parameters and artifact paths.
- `report.md`: performed methods, calculated findings, comparison scope, limitations and artifact links.
- `candidates.csv`: complete construct/variant inventory with stable IDs and evaluation status.
- `shortlist.csv`: selected constructs with ranks and declared selection rule.
- `metrics.csv`: quantitative computational measurements with metric definitions, units and evaluated population.
- `benchmark_comparison.csv`: paper-reported reference values and newly calculated values in separately scoped records.
- `provenance.json`: SHA-256 checksums for all produced artifacts linked to `task_id` and `run_id`.
- `structures/` and `raw/`: predicted multimer/complex structures and native tool outputs.

For a completed run, retain methods and prepared inputs under `runs/task_014_bispecific_asymmetric_developability_aggregation_viscosity/<run_id>/` and configuration under `config/tasks/task_014_bispecific_asymmetric_developability_aggregation_viscosity/<run_id>.json`, following the [environment specification](../../ENVIRONMENT_SPEC.md).

## Repository traceability

- task_id: `task_014_bispecific_asymmetric_developability_aggregation_viscosity`
- Environment: `bispecific_antibody_design`
- [Benchmark reference](../../benchmark/definitions/task_014_bispecific_asymmetric_developability_aggregation_viscosity/reference.md)
- [Execution records](../../runs/task_014_bispecific_asymmetric_developability_aggregation_viscosity/)
