# Benchmark: ADC Fc-Silencing vs. Fc-Effector Tuning Decision and Structural Audit

**Task ID:** `task_006_adc_fc_silencing_vs_effector_selection`

**Task:** [ADC Fc-Silencing vs. Fc-Effector Tuning Decision and Structural Audit](../../../tasks/task_006_adc_fc_silencing_vs_effector_selection/task.md)

## Target and Published Comparison Scope

**Domain context:** ADC off-target FcγR toxicity mitigation vs. dual-mechanism ADCC. **Endpoint:** Fc-variant safety/mechanism audit + conjugation-site/Fc-mutation compatibility.

**Published dataset / anchor scope:** Clinical ADC Fc-engineering profiles (ADCdb + World ADC Fc-silencing studies 2024–2026).

## Paper-Reported Computational Results and Reference Anchors

**Primary Sources:** World ADC San Diego / Seromyx ADC Fc profiling (2025–2026); Schlothauer et al. (2016) LALA-PG.

| Reference / Baseline | Metric / Anchor | Reported Scope / Value |
| --- | --- | --- |
| Fc-silenced ADC trend (2024–2026) | Safety rationale | Silencing FcγR binding reduces non-target immune/megakaryocyte payload uptake while preserving FcRn |

Paper-reported values remain strictly separate from newly computed run outputs. Populate `benchmark/evaluation/task_006_adc_fc_silencing_vs_effector_selection/cross_run/` only after completed calculations produce comparable records.

## Metric Definitions and Comparison Rules

- Never assume Fc silencing improves efficacy when target biology requires dual ADCC + payload cytotoxicity.
