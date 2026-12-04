# BM-PROT-005 — mixed human/E. coli proteome

- Benchmark ID: `BM-PROT-005` (assigned during the 2026-12-03 organizational migration)
- Task ID: `TASK-005-proteomics-end-to-end-mixed-proteome`
- Definition document version: 1
- Original evaluator revision/version: not recorded
- Evidence type: computational evaluation

## Objective and inputs

Evaluate the outputs requested by [TASK-005-proteomics-end-to-end-mixed-proteome](../../../tasks/TASK-005-proteomics-end-to-end-mixed-proteome/task.md) using the existing task-specific protocol below. The task defines the scientific question, experiment, input schema and required output schema.

Input: [proteinGroups.txt](../../../tasks/TASK-005-proteomics-end-to-end-mixed-proteome/proteinGroups.txt)  
SHA256: `d245d4dc5b7ccc1a75eb21d36d89ed3fd1ace01ca858bd8eef9d65e3cc1411ea`

This benchmark derives reference labels from the input annotations and experiment design; it has no separate reference-data directory.

## Evaluation implementation

- [Evaluator](../../evaluation/TASK-005-proteomics-end-to-end-mixed-proteome/evaluation.py) — SHA256 `c4d453f30ef1b467e858ef2054d4260175485e8ed3b3d3d60ae8073d5f8ea024`
- [Reference helper: reference_pipelines.py](../../evaluation/TASK-005-proteomics-end-to-end-mixed-proteome/reference_pipelines.py) — SHA256 `5f4d6156a49c9065449d94578111bac78b29db7d73ad083d0903affe329d4140`

The evaluator and its helpers are preserved byte-for-byte. Their code defines the exact calculations and edge cases; use the [current invocation guide](../../SCORING.md#running-an-evaluation), which supplies the relocated resource and result paths.

## Protocol and reference comparisons

- Human groups are unchanged; E. coli groups increase threefold in H versus L, corresponding to `log2(3)`. Mixed and other-species groups are omitted from species-based discovery scoring.
- The recall denominator includes unflagged E. coli groups with at least two positive LFQ measurements in each condition.
- References compare no normalization, all-protein median normalization, and human-anchor normalization with moderated tests, BH at 0.05, and absolute fold-change cutoffs of 0 or 1. Detection uses the highest reference recall among pipelines with FDP no greater than 0.1, then applies the agent's FDR penalty.
- Ranking is recall at 98% precision divided by the fixed published target of 0.72, capped at 1. Recall at 95% precision is also reported.
- Fold-change credit equally assesses the human baseline and species separation, allowing the expert reference's absolute errors before applying additional penalties.
- P-value integrity checks can suppress detection, FDR, and ranking credit. Cleaning and manifest consistency contribute separately.

## Score aggregation and interpretation

The following weights are copied from both saved evaluation reports for this task:

```json
{
  "cleaning": 0.1,
  "detection": 0.25,
  "fdr": 0.2,
  "ranking": 0.15,
  "fold_change": 0.15,
  "bookkeeping": 0.15
}
```

Required-file, schema and identifier gates are applied before performance scoring. A mandatory gate failure produces an overall score of zero. Scores range from 0 to 1; a score of 1 can mean matching or exceeding a reference standard rather than perfect accuracy. No universal scientific pass threshold is asserted for these tasks. See the shared [scoring mechanism](../../SCORING.md#scoring-mechanism) for interpretation.

## Historical executions and limitations

- [RUN-20261112-005 results](../../../results/TASK-005-proteomics-end-to-end-mixed-proteome/RUN-20261112-005/REPORT.md): [saved evaluation report](../../../results/TASK-005-proteomics-end-to-end-mixed-proteome/RUN-20261112-005/evaluation/benchmark_results_run_1.json).
- [RUN-20261118-005 results](../../../results/TASK-005-proteomics-end-to-end-mixed-proteome/RUN-20261118-005/REPORT.md): [saved evaluation report](../../../results/TASK-005-proteomics-end-to-end-mixed-proteome/RUN-20261118-005/evaluation/benchmark_results_run_2.json).

The saved reports were moved without recomputing them. Scientific validity, exact evaluator environment and original evaluator code revision have not been independently re-established. Dataset acquisition/version and licensing records are incomplete; no missing versions, dates or provenance have been fabricated. Synthetic metadata and fault descriptions remain evaluation-only resources.
