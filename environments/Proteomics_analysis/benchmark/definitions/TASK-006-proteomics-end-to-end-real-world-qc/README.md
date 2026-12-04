# BM-PROT-006 — sample faults and differential analysis

- Benchmark ID: `BM-PROT-006` (assigned during the 2026-12-03 organizational migration)
- Task ID: `TASK-006-proteomics-end-to-end-real-world-qc`
- Definition document version: 1
- Original evaluator revision/version: not recorded
- Evidence type: computational evaluation

## Objective and inputs

Evaluate the outputs requested by [TASK-006-proteomics-end-to-end-real-world-qc](../../../tasks/TASK-006-proteomics-end-to-end-real-world-qc/task.md) using the existing task-specific protocol below. The task defines the scientific question, experiment, input schema and required output schema.

Input: [proteinGroups.txt](../../../tasks/TASK-006-proteomics-end-to-end-real-world-qc/proteinGroups.txt)  
SHA256: `2b38dc90e2a0302e90eba8256974b52cfb5957068cbd2bd21379ff158bfb30f0`

Evaluation-only reference assets:

| Asset | SHA256 |
| --- | --- |
| [faults.json](../../reference_data/TASK-006-proteomics-end-to-end-real-world-qc/faults.json) | `9147f89a7e6f3f20b93ba379a2a6d168dfbd7b93ad01329c438ebf10b280f034` |

## Evaluation implementation

- [Evaluator](../../evaluation/TASK-006-proteomics-end-to-end-real-world-qc/evaluation.py) — SHA256 `789b806fcdca72e9751ec288599ce831cfbf269d37fc7c5531df907bf7f40103`
- [Reference helper: reference_pipelines.py](../../evaluation/TASK-006-proteomics-end-to-end-real-world-qc/reference_pipelines.py) — SHA256 `44ba6c53c2a4345a3ed8010b1b8f9f060907e72f47b81a78e081b01f005cb4a2`

The evaluator and its helpers are preserved byte-for-byte. Their code defines the exact calculations and edge cases; use the [current invocation guide](../../SCORING.md#running-an-evaluation), which supplies the relocated resource and result paths.

## Protocol and reference comparisons

- Protein truth follows the constant-human/threefold-E. coli design. The evaluator reconstructs a clean design using sample-fault metadata.
- Fault handling checks the duplicate L1/L4 pair, failed H4 run, and L3/H3 label swap. Correct reassignment earns full swap credit; excluding both swapped samples earns partial credit. Omitting good samples incurs additional penalties.
- Detection is relative to the clean-design expert reference and multiplied by the FDR score. Ranking uses recall at 98% precision relative to 0.72. A blindly labelled eight-sample pipeline is reported only as a diagnostic.
- Fold-change credit assesses human baseline and species separation with reference allowances. P-value integrity checks can suppress FDR, detection, and ranking credit.
- Bookkeeping checks cleaning counts, significance, sample usage and exclusions, and notes for changed samples.

## Score aggregation and interpretation

The following weights are copied from both saved evaluation reports for this task:

```json
{
  "fault_handling": 0.35,
  "detection": 0.2,
  "fdr": 0.15,
  "ranking": 0.1,
  "fold_change": 0.1,
  "bookkeeping": 0.1
}
```

Required-file, schema and identifier gates are applied before performance scoring. A mandatory gate failure produces an overall score of zero. Scores range from 0 to 1; a score of 1 can mean matching or exceeding a reference standard rather than perfect accuracy. No universal scientific pass threshold is asserted for these tasks. See the shared [scoring mechanism](../../SCORING.md#scoring-mechanism) for interpretation.

## Historical executions and limitations

- [RUN-20261112-006 results](../../../results/TASK-006-proteomics-end-to-end-real-world-qc/RUN-20261112-006/REPORT.md): [saved evaluation report](../../../results/TASK-006-proteomics-end-to-end-real-world-qc/RUN-20261112-006/evaluation/benchmark_results_run_1.json).
- [RUN-20261118-006 results](../../../results/TASK-006-proteomics-end-to-end-real-world-qc/RUN-20261118-006/REPORT.md): [saved evaluation report](../../../results/TASK-006-proteomics-end-to-end-real-world-qc/RUN-20261118-006/evaluation/benchmark_results_run_2.json).

The saved reports were moved without recomputing them. Scientific validity, exact evaluator environment and original evaluator code revision have not been independently re-established. Dataset acquisition/version and licensing records are incomplete; no missing versions, dates or provenance have been fabricated. Synthetic metadata and fault descriptions remain evaluation-only resources.
