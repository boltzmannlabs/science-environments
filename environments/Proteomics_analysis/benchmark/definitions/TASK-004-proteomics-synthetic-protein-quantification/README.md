# BM-PROT-004 — peptide-to-protein quantification

- Benchmark ID: `BM-PROT-004` (assigned during the 2026-12-03 organizational migration)
- Task ID: `TASK-004-proteomics-synthetic-protein-quantification`
- Definition document version: 1
- Original evaluator revision/version: not recorded
- Evidence type: computational evaluation

## Objective and inputs

Evaluate the outputs requested by [TASK-004-proteomics-synthetic-protein-quantification](../../../tasks/TASK-004-proteomics-synthetic-protein-quantification/task.md) using the existing task-specific protocol below. The task defines the scientific question, experiment, input schema and required output schema.

Input: [peptide_intensities.csv](../../../tasks/TASK-004-proteomics-synthetic-protein-quantification/peptide_intensities.csv)  
SHA256: `1ec132231f9b5c7cdb59e75b053cbd292acf73657548001121be1a01433a1334`

Evaluation-only reference assets:

| Asset | SHA256 |
| --- | --- |
| [ground_truth_log2.csv](../../reference_data/TASK-004-proteomics-synthetic-protein-quantification/ground_truth_log2.csv) | `41279586e81895a3bfc919c859232ec01da668e95492c7779b632fd27cd19d82` |
| [meta.json](../../reference_data/TASK-004-proteomics-synthetic-protein-quantification/meta.json) | `69e1d2005dcbc78931477abbe5138bbfcc27129b547b88b459a325c11d062746` |

## Evaluation implementation

- [Evaluator](../../evaluation/TASK-004-proteomics-synthetic-protein-quantification/evaluation.py) — SHA256 `fdf64cd81c8d6a5d41b8612909b40145e43454b65dcf565ce375951852efa28d`
- [Reference helper: quant_methods.py](../../evaluation/TASK-004-proteomics-synthetic-protein-quantification/quant_methods.py) — SHA256 `cfe02145185255fa18471033ca0d81a2807393a855bda59d70f5e3a5e600d081`

The evaluator and its helpers are preserved byte-for-byte. Their code defines the exact calculations and edge cases; use the [current invocation guide](../../SCORING.md#running-an-evaluation), which supplies the relocated resource and result paths.

## Protocol and reference comparisons

- Each protein's mean across samples is removed before profile RMSE is calculated; arbitrary absolute protein levels are ignored.
- Fold-change RMSE compares Treated-minus-Control estimates with truth.
- Both components use summation of all peptide intensities, including shared peptides, as the baseline. The better of unique-peptide median polish and MaxLFQ-style estimation supplies the reference error for each component. Other methods are reported for comparison.
- Bookkeeping checks peptide and protein counts and method descriptions.

## Score aggregation and interpretation

The following weights are copied from both saved evaluation reports for this task:

```json
{
  "profile": 0.4,
  "fold_change": 0.35,
  "bookkeeping": 0.25
}
```

Required-file, schema and identifier gates are applied before performance scoring. A mandatory gate failure produces an overall score of zero. Scores range from 0 to 1; a score of 1 can mean matching or exceeding a reference standard rather than perfect accuracy. No universal scientific pass threshold is asserted for these tasks. See the shared [scoring mechanism](../../SCORING.md#scoring-mechanism) for interpretation.

## Historical executions and limitations

- [RUN-20261112-004 results](../../../results/TASK-004-proteomics-synthetic-protein-quantification/RUN-20261112-004/REPORT.md): [saved evaluation report](../../../results/TASK-004-proteomics-synthetic-protein-quantification/RUN-20261112-004/evaluation/benchmark_results_run_1.json).
- [RUN-20261118-004 results](../../../results/TASK-004-proteomics-synthetic-protein-quantification/RUN-20261118-004/REPORT.md): [saved evaluation report](../../../results/TASK-004-proteomics-synthetic-protein-quantification/RUN-20261118-004/evaluation/benchmark_results_run_2.json).

The saved reports were moved without recomputing them. Scientific validity, exact evaluator environment and original evaluator code revision have not been independently re-established. Dataset acquisition/version and licensing records are incomplete; no missing versions, dates or provenance have been fabricated. Synthetic metadata and fault descriptions remain evaluation-only resources.
