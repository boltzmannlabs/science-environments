# Task: task_003_adcdb_therapeutic_index_ranking

**ADCdb Multi-Component Potency and Therapeutic-Index Ranking**

## Description

Build and evaluate a multi-modal predictor combining antibody sequence embeddings, linker/payload chemical fingerprints, and DAR metadata to rank ADC cellular potency (IC50) and selectivity on pinned ADCdb records.

## Target

**Domain Context:** Data-driven ADC activity and selectivity modeling\
**Evaluated Property / Endpoint:** Signed Spearman rho and AUROC for potent/selective ADCs on held-out target/scaffold splits\
**Molecular Format:** Multi-modal ADC record (mAb sequence + linker/payload SMILES + DAR + cell line)\
**Primary Reference / Dataset:** ADCdb (Shen et al. / Feng Zhu Lab, *Nucleic Acids Research* 52(D1), 2024)\
**Objective:** Benchmark multi-modal ML models on real ADCdb entries under leak-free target/payload splits

## Starting Inputs

- Load pinned ADCdb snapshot with verified antibody sequences, payload/linker SMILES, DAR and cell-line IC50 records.

## Design Constraints

- Use target-grouped and payload-grouped splits (never random row splits across identical antibody-payload pairs).
- Keep antigen-positive vs. antigen-negative cell-line measurements explicitly paired when computing selectivity.

## Evaluation Metrics

| Criterion | Measurements and Evidence | Evaluation Rule |
| --- | --- | --- |
| Potency ranking | Signed Spearman rho & RMSE on log10(IC50) across held-out splits | Stratified by payload class. |
| Ablations | Antibody-only vs. payload-only vs. full multi-modal model | Proves whether antibody features add real signal. |

Source references: Shen et al. / Zhu Lab, *ADCdb: the database of antibody-drug conjugates*, *Nucleic Acids Research* 52(D1) (2024).

Computational reference: [task-specific benchmark](../../benchmark/definitions/task_003_adcdb_therapeutic_index_ranking/reference.md).

## Expected Output

**Format:** `adc_design_bundle`\
**Directory after execution:** `results/task_003_adcdb_therapeutic_index_ranking/<run_id>/`

- `run.json`: scientific configuration, input identities, tools, parameters and artifact paths.
- `report.md`: performed methods, calculated findings, comparison scope, limitations and artifact links.
- `candidates.csv`: complete candidate or record inventory with stable IDs and evaluation status.
- `shortlist.csv`: selected candidates or decisions with ranks and declared selection rule.
- `metrics.csv`: calculated measurements with metric definitions, units and evaluated population.
- `benchmark_comparison.csv`: paper-reported reference values and newly calculated values in separately scoped records.
- `provenance.json`: SHA-256 checksums for all produced artifacts linked to `task_id` and `run_id`.
- `raw/` and `structures/`: native tool outputs and predicted structures when structural methods are used.

For a completed run, retain methods and prepared inputs under `runs/task_003_adcdb_therapeutic_index_ranking/<run_id>/` and configuration under `config/tasks/task_003_adcdb_therapeutic_index_ranking/<run_id>.json`, following the [environment specification](../../ENVIRONMENT_SPEC.md).

## Important Instructions

- Always include a payload-only baseline to verify the model is not merely memorizing cytotoxic payload potency.

## Repository traceability

- task_id: `task_003_adcdb_therapeutic_index_ranking`
- Environment: `adc_antibody_drug_conjugate_design`
- [Benchmark reference](../../benchmark/definitions/task_003_adcdb_therapeutic_index_ranking/reference.md)
- [Execution records](../../runs/task_003_adcdb_therapeutic_index_ranking/)
