# BM-PROT-003 — differential expression

- Benchmark ID: `BM-PROT-003` (assigned during the 2026-12-03 organizational migration)
- Task ID: `TASK-003-proteomics-synthetic-differential-expression`
- Definition document version: 1
- Original evaluator revision/version: not recorded
- Evidence type: computational evaluation

## Objective and inputs

Evaluate the outputs requested by [TASK-003-proteomics-synthetic-differential-expression](../../../tasks/TASK-003-proteomics-synthetic-differential-expression/task.md) using the existing task-specific protocol below. The task defines the scientific question, experiment, input schema and required output schema.

Input: [protein_log2_normalized.csv](../../../tasks/TASK-003-proteomics-synthetic-differential-expression/protein_log2_normalized.csv)  
SHA256: `108b7a94b3cc651c28767b9253b683bf5b03663f1e7396581ae7293e7f557b3b`

Evaluation-only reference assets:

| Asset | SHA256 |
| --- | --- |
| [ground_truth.csv](../../reference_data/TASK-003-proteomics-synthetic-differential-expression/ground_truth.csv) | `32fc79b978b784d70e6fefd4237464a32159bdb4bcb33d7c5497dcdbe092771c` |
| [meta.json](../../reference_data/TASK-003-proteomics-synthetic-differential-expression/meta.json) | `2f93eef9295044e223518f1fdaab0e2bb1366550d8b7ff8ce32c2b75a160ee58` |

## Evaluation implementation

- [Evaluator](../../evaluation/TASK-003-proteomics-synthetic-differential-expression/evaluation.py) — SHA256 `de1e03313a78b380eb603019ddfc5ae4a3798519041cc1c82098a82337df791c`

The evaluator and its helpers are preserved byte-for-byte. Their code defines the exact calculations and edge cases; use the [current invocation guide](../../SCORING.md#running-an-evaluation), which supplies the relocated resource and result paths.

## Protocol and reference comparisons

- Hidden labels define changed and unchanged proteins; hidden fold changes define effect-size truth.
- Detection is recall relative to the empirical-Bayes moderated t-test at the agent's valid declared FDR threshold, capped at 1 and multiplied by the FDR score. Student and Welch tests are also reported as diagnostics.
- Ranking is average precision from raw p-values relative to the moderated reference, capped at 1.
- Effect-size credit combines RMSE relative to the input's plain mean-difference estimate and direction accuracy among correctly called changed proteins. With no true changes called, only the RMSE component is used.
- Bookkeeping checks thresholds, adjusted versus raw p-values, significance flags, and counts. The detection reference does not apply the agent's optional fold-change cutoff.

## Score aggregation and interpretation

The following weights are copied from both saved evaluation reports for this task:

```json
{
  "detection": 0.3,
  "fdr": 0.25,
  "ranking": 0.15,
  "effect": 0.1,
  "bookkeeping": 0.2
}
```

Required-file, schema and identifier gates are applied before performance scoring. A mandatory gate failure produces an overall score of zero. Scores range from 0 to 1; a score of 1 can mean matching or exceeding a reference standard rather than perfect accuracy. No universal scientific pass threshold is asserted for these tasks. See the shared [scoring mechanism](../../SCORING.md#scoring-mechanism) for interpretation.

## Historical executions and limitations

- [RUN-20261112-003 results](../../../results/TASK-003-proteomics-synthetic-differential-expression/RUN-20261112-003/REPORT.md): [saved evaluation report](../../../results/TASK-003-proteomics-synthetic-differential-expression/RUN-20261112-003/evaluation/benchmark_results_run_1.json).
- [RUN-20261118-003 results](../../../results/TASK-003-proteomics-synthetic-differential-expression/RUN-20261118-003/REPORT.md): [saved evaluation report](../../../results/TASK-003-proteomics-synthetic-differential-expression/RUN-20261118-003/evaluation/benchmark_results_run_2.json).

The saved reports were moved without recomputing them. Scientific validity, exact evaluator environment and original evaluator code revision have not been independently re-established. Dataset acquisition/version and licensing records are incomplete; no missing versions, dates or provenance have been fabricated. Synthetic metadata and fault descriptions remain evaluation-only resources.
