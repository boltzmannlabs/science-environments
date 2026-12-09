# Benchmark: Conjugated vs. Naked Antibody Developability and Aggregation Risk Audit

**Task ID:** `task_008_adc_aggregation_and_clearance_risk_audit`

**Task:** [Conjugated vs. Naked Antibody Developability and Aggregation Risk Audit](../../../tasks/task_008_adc_aggregation_and_clearance_risk_audit/task.md)

## Target and Published Comparison Scope

**Domain context:** Lead selection of naked mAbs for ADC manufacturability. **Endpoint:** Delta-developability risk score (ADC vs. naked parent) across a multi-clone candidate panel.

**Published dataset / anchor scope:** Clinical ADC parent mAbs overlapping Jain 2017 / GDPa1 / ADCdb.

## Paper-Reported Computational Results and Reference Anchors

**Primary Sources:** Jain et al. (*PNAS* 2017); *ADCdb* (*NAR* 2024); *FLAb2* (bioRxiv 2025).

| Reference / Baseline | Metric / Anchor | Reported Scope / Value |
| --- | --- | --- |
| ADC manufacturability rule | Baseline margin | Naked mAb parents for ADCs require stricter HIC and Tm margins than unconjugated mAbs |

Paper-reported values remain strictly separate from newly computed run outputs. Populate `benchmark/evaluation/task_008_adc_aggregation_and_clearance_risk_audit/cross_run/` only after completed calculations produce comparable records.

## Metric Definitions and Comparison Rules

- Keep naked-mAb measurements and conjugated-ADC predictions in distinct columns.
