# BM-PROT-007 — UPS1 low-abundance spike-in

- Benchmark ID: `BM-PROT-007` (assigned during the 2026-12-03 organizational migration)
- Task ID: `TASK-007-proteomics-end-to-end-spike-in-low-abundance`
- Definition document version: 1
- Original evaluator revision/version: not recorded
- Evidence type: computational evaluation

## Objective and inputs

Evaluate the outputs requested by [TASK-007-proteomics-end-to-end-spike-in-low-abundance](../../../tasks/TASK-007-proteomics-end-to-end-spike-in-low-abundance/task.md) using the existing task-specific protocol below. The task defines the scientific question, experiment, input schema and required output schema.

Input: [proteinGroups.txt](../../../tasks/TASK-007-proteomics-end-to-end-spike-in-low-abundance/proteinGroups.txt)  
SHA256: `6c82c8dff514bc629ebe22a05a96848f8d3ced0086247ec08f80d33d78803b8d`

This benchmark derives reference labels from the input annotations and experiment design; it has no separate reference-data directory.

## Evaluation implementation

- [Evaluator](../../evaluation/TASK-007-proteomics-end-to-end-spike-in-low-abundance/evaluation.py) — SHA256 `e90de7488789b7522e2c1c2776d31cbfcad86c6171b2a67f2a4ce05e881c518c`
- [Reference helper: reference_pipelines.py](../../evaluation/TASK-007-proteomics-end-to-end-spike-in-low-abundance/reference_pipelines.py) — SHA256 `c54811365f3571021a8c74c1c057c82e085ce679824eb44706a503d3e31e38fe`

The evaluator and its helpers are preserved byte-for-byte. Their code defines the exact calculations and edge cases; use the [current invocation guide](../../SCORING.md#running-an-evaluation), which supplies the relocated resource and result paths.

## Protocol and reference comparisons

- UPS1 groups identified by `_UPS` in FASTA headers are changed; unflagged background groups are unchanged. The recall denominator includes unflagged UPS1 groups with at least two positive measurements at the higher amount.
- References use strict observed-value testing, strict testing with a fold-change cutoff, a presence/absence extension, and downshift imputation. The highest-F1 reference is selected per contrast to calibrate detection and the reference-based FDP allowance.
- Detection is relative recall multiplied by the FDR score. P-value integrity is checked on test-based rows.
- Fold-change credit compares median UPS1 changes with the known ratio, allowing the smallest reference median error, and checks the background median against zero. Presence/absence rows may omit statistics but still contribute to discovery counts.

| Contrast | Higher amount | Lower amount | Expected log2 change | Weight within contrast total |
| --- | --- | --- | --- | --- |
| C1 | 25000 amol | 2500 amol | 3.322 | 25% |
| C2 | 5000 amol | 500 amol | 3.322 | 40% |
| C3 | 2500 amol | 500 amol | 2.322 | 35% |

Within each contrast, detection contributes 50%, FDR control 30%, and fold-change accuracy 20%:

```text
contrast_score = 0.50 * detection + 0.30 * fdr + 0.20 * fold_change
overall_score = 0.85 * (0.25 * C1 + 0.40 * C2 + 0.35 * C3)
              + 0.05 * cleaning + 0.10 * bookkeeping
```

## Score aggregation and interpretation

The following weights are copied from both saved evaluation reports for this task:

```json
{
  "top": {
    "contrasts": 0.85,
    "cleaning": 0.05,
    "bookkeeping": 0.1
  },
  "contrasts": {
    "C1": 0.25,
    "C2": 0.4,
    "C3": 0.35
  },
  "within_contrast": {
    "detection": 0.5,
    "fdr": 0.3,
    "fold_change": 0.2
  }
}
```

Required-file, schema and identifier gates are applied before performance scoring. A mandatory gate failure produces an overall score of zero. Scores range from 0 to 1; a score of 1 can mean matching or exceeding a reference standard rather than perfect accuracy. No universal scientific pass threshold is asserted for these tasks. See the shared [scoring mechanism](../../SCORING.md#scoring-mechanism) for interpretation.

## Historical executions and limitations

- [RUN-20261112-007 results](../../../results/TASK-007-proteomics-end-to-end-spike-in-low-abundance/RUN-20261112-007/REPORT.md): [saved evaluation report](../../../results/TASK-007-proteomics-end-to-end-spike-in-low-abundance/RUN-20261112-007/evaluation/benchmark_results_run_1.json).
- [RUN-20261118-007 results](../../../results/TASK-007-proteomics-end-to-end-spike-in-low-abundance/RUN-20261118-007/REPORT.md): [saved evaluation report](../../../results/TASK-007-proteomics-end-to-end-spike-in-low-abundance/RUN-20261118-007/evaluation/benchmark_results_run_2.json).

The saved reports were moved without recomputing them. Scientific validity, exact evaluator environment and original evaluator code revision have not been independently re-established. Dataset acquisition/version and licensing records are incomplete; no missing versions, dates or provenance have been fabricated. Synthetic metadata and fault descriptions remain evaluation-only resources.
