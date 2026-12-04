# Results — TASK-005-proteomics-end-to-end-mixed-proteome / RUN-20261112-005

## Execution summary

- Task: [TASK-005-proteomics-end-to-end-mixed-proteome](../../../tasks/TASK-005-proteomics-end-to-end-mixed-proteome/task.md)
- Run: [RUN-20261112-005](../../../runs/TASK-005-proteomics-end-to-end-mixed-proteome/RUN-20261112-005/run.json)
- Model label: `gpt-6-sol`; recorded variants: `gpt-6-sol`.
- Historical execution status: `completed`; archive status: `historical_import`.
- Task request: `2026-11-12T09:42:53.899079Z`; completion response: `2026-11-12T09:48:39.271307Z` (UTC).
- Elapsed task time: 5m 45s (345.372227 seconds). This includes retries and waits; it is not isolated analysis-script runtime.
- Original analysis code revision and exact resolved environment and runtime settings: not recovered.

## Inputs and recorded method

The [input manifest](../../../runs/TASK-005-proteomics-end-to-end-mixed-proteome/RUN-20261112-005/input_manifest.json) records the preserved repository dataset and checksum. The public record references the archived input rather than a private execution workspace.

- [task_input](../../../tasks/TASK-005-proteomics-end-to-end-mixed-proteome/proteinGroups.txt); SHA256: `d245d4dc5b7ccc1a75eb21d36d89ed3fd1ace01ca858bd8eef9d65e3cc1411ea`.

Processing settings and counts are preserved in the [historical analysis manifest](artifacts/run_manifest.json) and [saved analysis report](artifacts/analysis_report.txt). These are reported historical records, not a complete resolved runtime settings snapshot.

- **Filtering rule:** Test only clean protein groups with positive LFQ intensities in at least 2 of 3 H and at least 2 of 3 L runs; zero or blank is missing, not quantified. No significance test for others.
- **Normalization method:** Log2 LFQ; subtract per-run median of protein groups identified as human and observed in all 6 samples (human protein amount fixed by design); subtract remaining median H-minus-L of these same complete human groups from each H run. Avoid whole-proteome scaling because E. coli mass intentionally changes.
- **Imputation method:** none
- **Test method:** Independent-group two-sided empirical-Bayes moderated pooled-variance t test on log2 LFQ values, n=2-3 per group, residual df=nH+nL-2; prior variance from log-variance moments of 6-run complete tested groups (prior df=3.30672, prior variance=0.0492111); BH correction across all tested groups; significant when adjusted p < 0.05 and absolute log2FC >= 1.0.
- **Processing order:** Read input -> remove + reverse, contaminant and only-by-site rows (union) -> zero LFQ to missing -> log2 -> normalize each run to complete human anchor and residual H-L offset -> retain >=2 valid runs per condition -> estimate H-L log2FC and moderated t p-values -> BH-adjust over tested groups -> apply FDR and fold-change cutoffs.

Recorded numerical settings and counts:

| Field | Value |
| --- | ---: |
| `total_protein_groups` | 6694 |
| `removed_reverse` | 84 |
| `removed_contaminant` | 44 |
| `removed_only_identified_by_site` | 80 |
| `protein_groups_after_cleaning` | 6507 |
| `proteins_tested` | 5019 |
| `n_significant` | 1552 |
| `fdr_threshold` | 0.05 |
| `fold_change_cutoff` | 1.0 |

## Results and benchmark evaluation

Saved benchmark score: **0.9998 / 1**. The saved validation gate records **passed**. See the [complete historical evaluation report](evaluation/benchmark_results_run_1.json) for raw metrics, gate diagnostics, reference methods, and aggregation rules.

| Component | Saved score |
| --- | ---: |
| cleaning | 1.0000 |
| fdr | 1.0000 |
| detection | 1.0000 |
| ranking | 1.0000 |
| fold change | 0.9988 |
| bookkeeping | 1.0000 |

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

- [Run record](../../../runs/TASK-005-proteomics-end-to-end-mixed-proteome/RUN-20261112-005/run.json).
- [Input manifest](../../../runs/TASK-005-proteomics-end-to-end-mixed-proteome/RUN-20261112-005/input_manifest.json).
- [Script manifest](../../../runs/TASK-005-proteomics-end-to-end-mixed-proteome/RUN-20261112-005/script_manifest.json) (4 archived code files).
- [Execution/session evidence](../../../runs/TASK-005-proteomics-end-to-end-mixed-proteome/RUN-20261112-005/execution_evidence.json).
- [Result provenance](provenance.json).
- [Reconstructed execution event index](../../../runs/TASK-005-proteomics-end-to-end-mixed-proteome/RUN-20261112-005/logs/execution_events.jsonl); this is metadata from recorded messages, not raw terminal stdout/stderr.
