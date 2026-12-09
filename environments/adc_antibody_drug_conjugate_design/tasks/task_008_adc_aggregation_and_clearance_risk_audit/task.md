# Task: task_008_adc_aggregation_and_clearance_risk_audit

**Conjugated vs. Naked Antibody Developability and Aggregation Risk Audit**

## Description

Quantify how conjugating a declared linker-payload at DAR 2–8 shifts a parent antibody's baseline developability profile (Tm, hydrophobic patch PSH, self-association, PTM exposure) to triage naked mAb leads suitable for ADC conversion.

## Target

**Domain Context:** Lead selection of naked mAbs for ADC manufacturability\
**Evaluated Property / Endpoint:** Delta-developability risk score (ADC vs. naked parent) across a multi-clone candidate panel\
**Molecular Format:** Panel of paired VH/VL IgG1 candidates +/- conjugated linker-payload\
**Primary Reference / Dataset:** Clinical ADC parent mAbs overlapping Jain 2017 / GDPa1 / ADCdb\
**Objective:** Identify parent mAbs that tolerate hydrophobic payload conjugation without crossing aggregation thresholds

## Starting Inputs

- Load candidate parent mAb sequences/structures, baseline developability data, and target linker-payload SMILES + DAR.

## Design Constraints

- Score both naked mAb and conjugated construct under matched structural protocols.

## Evaluation Metrics

| Criterion | Measurements and Evidence | Evaluation Rule |
| --- | --- | --- |
| Triage ranking | Delta hydrophobic patch, predicted HIC shift, and baseline Tm margin | Flags clones with marginal baseline solubility. |

Source references: Jain et al. (*PNAS* 2017); *ADCdb* (*NAR* 2024); *FLAb2* (bioRxiv 2025).

Computational reference: [task-specific benchmark](../../benchmark/definitions/task_008_adc_aggregation_and_clearance_risk_audit/reference.md).

## Expected Output

**Format:** `adc_design_bundle`\
**Directory after execution:** `results/task_008_adc_aggregation_and_clearance_risk_audit/<run_id>/`

- `run.json`: scientific configuration, input identities, tools, parameters and artifact paths.
- `report.md`: performed methods, calculated findings, comparison scope, limitations and artifact links.
- `candidates.csv`: complete candidate or record inventory with stable IDs and evaluation status.
- `shortlist.csv`: selected candidates or decisions with ranks and declared selection rule.
- `metrics.csv`: calculated measurements with metric definitions, units and evaluated population.
- `benchmark_comparison.csv`: paper-reported reference values and newly calculated values in separately scoped records.
- `provenance.json`: SHA-256 checksums for all produced artifacts linked to `task_id` and `run_id`.
- `raw/` and `structures/`: native tool outputs and predicted structures when structural methods are used.

For a completed run, retain methods and prepared inputs under `runs/task_008_adc_aggregation_and_clearance_risk_audit/<run_id>/` and configuration under `config/tasks/task_008_adc_aggregation_and_clearance_risk_audit/<run_id>.json`, following the [environment specification](../../ENVIRONMENT_SPEC.md).

## Important Instructions

- Explain clearly why a naked mAb with borderline HIC/AC-SINS becomes undevelopable once loaded with DAR 4–8 hydrophobic payloads.

## Repository traceability

- task_id: `task_008_adc_aggregation_and_clearance_risk_audit`
- Environment: `adc_antibody_drug_conjugate_design`
- [Benchmark reference](../../benchmark/definitions/task_008_adc_aggregation_and_clearance_risk_audit/reference.md)
- [Execution records](../../runs/task_008_adc_aggregation_and_clearance_risk_audit/)
