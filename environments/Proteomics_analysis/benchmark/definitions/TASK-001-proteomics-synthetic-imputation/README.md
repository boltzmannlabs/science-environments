# BM-PROT-001 — QC, log2 transformation, and imputation

- Benchmark ID: `BM-PROT-001` (assigned during the 2026-12-03 organizational migration)
- Task ID: `TASK-001-proteomics-synthetic-imputation`
- Definition document version: 1
- Original evaluator revision/version: not recorded
- Evidence type: computational evaluation

## Objective and inputs

Evaluate the outputs requested by [TASK-001-proteomics-synthetic-imputation](../../../tasks/TASK-001-proteomics-synthetic-imputation/task.md) using the existing task-specific protocol below. The task defines the scientific question, experiment, input schema and required output schema.

Input: [raw_protein_intensities.csv](../../../tasks/TASK-001-proteomics-synthetic-imputation/raw_protein_intensities.csv)  
SHA256: `0eca9abd4278a6e0f086bb96d15b659b6b882c01caba9611cd8a4c604c0a99df`

Evaluation-only reference assets:

| Asset | SHA256 |
| --- | --- |
| [ground_truth_log2.csv](../../reference_data/TASK-001-proteomics-synthetic-imputation/ground_truth_log2.csv) | `96da2cafe4f0159621906cc32ab4481513eb9c77e1c64cb93b6669520a0b5383` |
| [meta.json](../../reference_data/TASK-001-proteomics-synthetic-imputation/meta.json) | `1acf4362c810374be80c8d08c1f4435ccc51fc4d68769b257c561e7c301e3f53` |

## Evaluation implementation

- [Evaluator](../../evaluation/TASK-001-proteomics-synthetic-imputation/evaluation.py) — SHA256 `b24ce7ee8ffc782912170e10ae7343cfc8d5632ccf37ad4df3434e440ff1db3d`

The evaluator and its helpers are preserved byte-for-byte. Their code defines the exact calculations and edge cases; use the [current invocation guide](../../SCORING.md#running-an-evaluation), which supplies the relocated resource and result paths.

## Protocol and reference comparisons

- Integrity measures preservation of observed cells after log2 transformation, with a `1e-6` alteration tolerance.
- QC averages exclusion recall for designated low-confidence spike rows and retention of adequately measured non-spike proteins with at least three observed values.
- Imputation RMSE uses originally missing cells with available truth in retained proteins. Column-median imputation defines the baseline; the best of column median, row mean, KNN with five neighbours, and deterministic downshift imputation defines the reference. References use the same truth-covered retained rows as the scored output.
- Bookkeeping checks statuses, exclusion reasons, retained IDs, and manifest counts.

## Score aggregation and interpretation

The following weights are copied from both saved evaluation reports for this task:

```json
{
  "integrity": 0.15,
  "bookkeeping": 0.15,
  "qc": 0.25,
  "imputation": 0.45
}
```

Required-file, schema and identifier gates are applied before performance scoring. A mandatory gate failure produces an overall score of zero. Scores range from 0 to 1; a score of 1 can mean matching or exceeding a reference standard rather than perfect accuracy. No universal scientific pass threshold is asserted for these tasks. See the shared [scoring mechanism](../../SCORING.md#scoring-mechanism) for interpretation.

## Historical executions and limitations

- [RUN-20261111-001 results](../../../results/TASK-001-proteomics-synthetic-imputation/RUN-20261111-001/REPORT.md): [saved evaluation report](../../../results/TASK-001-proteomics-synthetic-imputation/RUN-20261111-001/evaluation/benchmark_results_run_1.json).
- [RUN-20261118-001 results](../../../results/TASK-001-proteomics-synthetic-imputation/RUN-20261118-001/REPORT.md): [saved evaluation report](../../../results/TASK-001-proteomics-synthetic-imputation/RUN-20261118-001/evaluation/benchmark_results_run_2.json).

The saved reports were moved without recomputing them. Scientific validity, exact evaluator environment and original evaluator code revision have not been independently re-established. Dataset acquisition/version and licensing records are incomplete; no missing versions, dates or provenance have been fabricated. Synthetic metadata and fault descriptions remain evaluation-only resources.
