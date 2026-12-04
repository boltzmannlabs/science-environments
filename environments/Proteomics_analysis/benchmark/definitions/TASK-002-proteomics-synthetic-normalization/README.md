# BM-PROT-002 — normalization

- Benchmark ID: `BM-PROT-002` (assigned during the 2026-12-03 organizational migration)
- Task ID: `TASK-002-proteomics-synthetic-normalization`
- Definition document version: 1
- Original evaluator revision/version: not recorded
- Evidence type: computational evaluation

## Objective and inputs

Evaluate the outputs requested by [TASK-002-proteomics-synthetic-normalization](../../../tasks/TASK-002-proteomics-synthetic-normalization/task.md) using the existing task-specific protocol below. The task defines the scientific question, experiment, input schema and required output schema.

Input: [raw_protein_intensities.csv](../../../tasks/TASK-002-proteomics-synthetic-normalization/raw_protein_intensities.csv)  
SHA256: `e8e785b16422d63bca027db60b8efdd4fad9d8c96818d6c37fb82f24edb4a07b`

Evaluation-only reference assets:

| Asset | SHA256 |
| --- | --- |
| [ground_truth_log2.csv](../../reference_data/TASK-002-proteomics-synthetic-normalization/ground_truth_log2.csv) | `bd22ae079464e05b1ee2fb01c950f2b6ce365fefcad1ef911d4b86fcb9c973d3` |
| [meta.json](../../reference_data/TASK-002-proteomics-synthetic-normalization/meta.json) | `58f2eec848ef36782d23ef6f2807cb376bbf2979e51c710c09cd436d17a9fdbf` |

## Evaluation implementation

- [Evaluator](../../evaluation/TASK-002-proteomics-synthetic-normalization/evaluation.py) — SHA256 `11ae46a117a75a8d916cee553213d4106218379bb5f167d745fe8c0e5d5908b0`

The evaluator and its helpers are preserved byte-for-byte. Their code defines the exact calculations and edge cases; use the [current invocation guide](../../SCORING.md#running-an-evaluation), which supplies the relocated resource and result paths.

## Protocol and reference comparisons

- One global offset is ignored when comparing abundances with truth, allowing zero-centred or intensity-level-centred outputs.
- Alignment measures residual sample offsets. Accuracy measures offset-free RMSE on observed cells. No normalization defines the baseline; the better of mean and median centering supplies the reference for each component. Quantile normalization is diagnostic, not a reference target for these components.
- Biological preservation measures systematic fold-change bias and protein-specific distortion on complete rows, using reference allowances and fixed tolerances.
- Integrity checks within-sample ordering of observed values using Spearman correlation of at least 0.999.
- Missing-cell accuracy is compared with column-median, row-mean, and KNN imputation on median-centred data. Manifest consistency is scored separately.

## Score aggregation and interpretation

The following weights are copied from both saved evaluation reports for this task:

```json
{
  "alignment": 0.3,
  "biology": 0.25,
  "accuracy": 0.15,
  "integrity": 0.1,
  "imputation": 0.1,
  "bookkeeping": 0.1
}
```

Required-file, schema and identifier gates are applied before performance scoring. A mandatory gate failure produces an overall score of zero. Scores range from 0 to 1; a score of 1 can mean matching or exceeding a reference standard rather than perfect accuracy. No universal scientific pass threshold is asserted for these tasks. See the shared [scoring mechanism](../../SCORING.md#scoring-mechanism) for interpretation.

## Historical executions and limitations

- [RUN-20261111-002 results](../../../results/TASK-002-proteomics-synthetic-normalization/RUN-20261111-002/REPORT.md): [saved evaluation report](../../../results/TASK-002-proteomics-synthetic-normalization/RUN-20261111-002/evaluation/benchmark_results_run_1.json).
- [RUN-20261118-002 results](../../../results/TASK-002-proteomics-synthetic-normalization/RUN-20261118-002/REPORT.md): [saved evaluation report](../../../results/TASK-002-proteomics-synthetic-normalization/RUN-20261118-002/evaluation/benchmark_results_run_2.json).

The saved reports were moved without recomputing them. Scientific validity, exact evaluator environment and original evaluator code revision have not been independently re-established. Dataset acquisition/version and licensing records are incomplete; no missing versions, dates or provenance have been fabricated. Synthetic metadata and fault descriptions remain evaluation-only resources.
