# Task: task_006_adc_fc_silencing_vs_effector_selection

**ADC Fc-Silencing vs. Fc-Effector Tuning Decision and Structural Audit**

## Description

Evaluate whether an ADC construct should retain wild-type IgG1 Fc effector function or incorporate Fc-silencing mutations (e.g., LALA-PG, STR) to prevent FcγR-mediated off-target uptake (such as megakaryocyte thrombocytopenia or hepatic Kupffer-cell toxicity).

## Target

**Domain Context:** ADC off-target FcγR toxicity mitigation vs. dual-mechanism ADCC\
**Evaluated Property / Endpoint:** Fc-variant safety/mechanism audit + conjugation-site/Fc-mutation compatibility\
**Molecular Format:** Full-length IgG1 ADC scaffold\
**Primary Reference / Dataset:** Clinical ADC Fc-engineering profiles (ADCdb + World ADC Fc-silencing studies 2024–2026)\
**Objective:** Prevent FcγR-driven off-target ADC toxicity while verifying compatibility with conjugation sites and FcRn PK

## Starting Inputs

- Load ADC target/payload toxicity profile, conjugation site coordinates, and candidate Fc variants (WT, LALA-PG, STR, YTE).

## Design Constraints

- Check structural distance and stability interaction between Fc-silencing mutations and Fc conjugation sites (e.g., Q295/K248/S400C).

## Evaluation Metrics

| Criterion | Measurements and Evidence | Evaluation Rule |
| --- | --- | --- |
| Compatibility check | Zero adverse ddG epistasis between Fc-silencing edits and conjugation site | Verified via FoldX/Rosetta. |
| FcRn preservation | Retention of pH 6.0 FcRn binding interface | Ensures ADC half-life is not compromised. |

Source references: World ADC San Diego / Seromyx ADC Fc profiling (2025–2026); Schlothauer et al. (2016) LALA-PG.

Computational reference: [task-specific benchmark](../../benchmark/definitions/task_006_adc_fc_silencing_vs_effector_selection/reference.md).

## Expected Output

**Format:** `adc_design_bundle`\
**Directory after execution:** `results/task_006_adc_fc_silencing_vs_effector_selection/<run_id>/`

- `run.json`: scientific configuration, input identities, tools, parameters and artifact paths.
- `report.md`: performed methods, calculated findings, comparison scope, limitations and artifact links.
- `candidates.csv`: complete candidate or record inventory with stable IDs and evaluation status.
- `shortlist.csv`: selected candidates or decisions with ranks and declared selection rule.
- `metrics.csv`: calculated measurements with metric definitions, units and evaluated population.
- `benchmark_comparison.csv`: paper-reported reference values and newly calculated values in separately scoped records.
- `provenance.json`: SHA-256 checksums for all produced artifacts linked to `task_id` and `run_id`.
- `raw/` and `structures/`: native tool outputs and predicted structures when structural methods are used.

For a completed run, retain methods and prepared inputs under `runs/task_006_adc_fc_silencing_vs_effector_selection/<run_id>/` and configuration under `config/tasks/task_006_adc_fc_silencing_vs_effector_selection/<run_id>.json`, following the [environment specification](../../ENVIRONMENT_SPEC.md).

## Important Instructions

- Explicitly flag payloads with known thrombocytopenia or ocular toxicity where FcγR uptake amplifies dose-limiting toxicity.

## Repository traceability

- task_id: `task_006_adc_fc_silencing_vs_effector_selection`
- Environment: `adc_antibody_drug_conjugate_design`
- [Benchmark reference](../../benchmark/definitions/task_006_adc_fc_silencing_vs_effector_selection/reference.md)
- [Execution records](../../runs/task_006_adc_fc_silencing_vs_effector_selection/)
