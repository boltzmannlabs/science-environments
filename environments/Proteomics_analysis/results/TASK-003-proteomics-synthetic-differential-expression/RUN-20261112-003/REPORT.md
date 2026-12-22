# Results — TASK-003-proteomics-synthetic-differential-expression / RUN-20261112-003

## Execution summary

- Task: [TASK-003-proteomics-synthetic-differential-expression](../../../tasks/TASK-003-proteomics-synthetic-differential-expression/task.md)
- Run: [RUN-20261112-003](../../../runs/TASK-003-proteomics-synthetic-differential-expression/RUN-20261112-003/run.json)
- Model label: `gpt-6-sol`; recorded variants: `gpt-6-sol`.
- Historical execution status: `completed`; archive status: `historical_import`.
- Task request: `2026-11-12T05:21:13.743773Z`; completion response: `2026-11-12T05:24:53.614115Z` (UTC).
- Elapsed task time: 3m 40s (219.870341 seconds). This includes retries and waits; it is not isolated analysis-script runtime.
- Original analysis code revision and exact resolved environment and runtime settings: not recovered.

## Inputs and recorded method

The [input manifest](../../../runs/TASK-003-proteomics-synthetic-differential-expression/RUN-20261112-003/input_manifest.json) records the preserved repository dataset and checksum. The public record references the archived input rather than a private execution workspace.

- [task_input](../../../tasks/TASK-003-proteomics-synthetic-differential-expression/protein_log2_normalized.csv); SHA256: `108b7a94b3cc651c28767b9253b683bf5b03663f1e7396581ae7293e7f557b3b`.

Processing settings and counts are preserved in the [historical analysis manifest](artifacts/run_manifest.json) and [saved analysis report](artifacts/analysis_report.txt). These are reported historical records, not a complete resolved runtime settings snapshot.

- **Test method:** Two-sided independent-groups moderated pooled-variance t test; 3 versus 3 replicates; residual df=4; empirical-Bayes scaled-inverse-chi-square variance prior with 12-bin PCHIP abundance trend; prior df fitted from log-variance moments; posterior df=4+prior df
- **Multiple testing correction:** Benjamini-Hochberg FDR across all 500 proteins

Recorded numerical settings and counts:

| Field | Value |
| --- | ---: |
| `total_proteins` | 500 |
| `n_significant` | 23 |
| `n_up` | 12 |
| `n_down` | 11 |
| `fdr_threshold` | 0.05 |

## Results and benchmark evaluation

Saved benchmark score: **1.0000 / 1**. The saved validation gate records **passed**. See the [complete historical evaluation report](evaluation/benchmark_results_run_1.json) for raw metrics, gate diagnostics, reference methods, and aggregation rules.

| Component | Saved score |
| --- | ---: |
| bookkeeping | 1.0000 |
| fdr | 1.0000 |
| detection | 1.0000 |
| ranking | 1.0000 |
| effect | 1.0000 |

Historical output files:

- [analysis_report.txt](artifacts/analysis_report.txt).
- [de_results.csv](artifacts/de_results.csv).
- [run_manifest.json](artifacts/run_manifest.json).

## Validation, interpretation, and limits

This report was assembled during archive organization. Existing inputs, scripts, outputs, and evaluation files were linked and checksummed; no scientific analysis or evaluator was rerun. A saved gate pass does not independently establish scientific validity.

Scores use task-specific rubrics and can saturate at 1 when a reference standard is met or exceeded. They are not percentages of scientific correctness, and scores across different tasks are not directly interchangeable. Each run represents one historical execution. Model identifiers are documented in the execution evidence.

Historical filenames and extensions are retained. Provenance identifies each public artifact and its published checksum. Some report copies have sanitized input-path text; their original and published hashes are recorded separately.

Public script copies use repository-relative input defaults and a separate `work/` output workspace, with optional `PROTEOMICS_INPUT`, `PROTEOMICS_OUTPUT` and `PROTEOMICS_WORKDIR` overrides. Some executions were recovered as code cells with persistent interpreter state or intermediate-file dependencies. Review runtime dependencies before a future execution; keep the archived results unchanged.

## Reproducibility evidence

- [Run record](../../../runs/TASK-003-proteomics-synthetic-differential-expression/RUN-20261112-003/run.json).
- [Input manifest](../../../runs/TASK-003-proteomics-synthetic-differential-expression/RUN-20261112-003/input_manifest.json).
- [Script manifest](../../../runs/TASK-003-proteomics-synthetic-differential-expression/RUN-20261112-003/script_manifest.json) (1 archived code files).
- [Execution/session evidence](../../../runs/TASK-003-proteomics-synthetic-differential-expression/RUN-20261112-003/execution_evidence.json).
- [Result provenance](provenance.json).
- [Reconstructed execution event index](../../../runs/TASK-003-proteomics-synthetic-differential-expression/RUN-20261112-003/logs/execution_events.jsonl); this is metadata from recorded messages, not raw terminal stdout/stderr.
