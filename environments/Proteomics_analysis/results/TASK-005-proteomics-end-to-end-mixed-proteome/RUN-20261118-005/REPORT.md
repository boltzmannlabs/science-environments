# Results — TASK-005-proteomics-end-to-end-mixed-proteome / RUN-20261118-005

## Execution summary

- Task: [TASK-005-proteomics-end-to-end-mixed-proteome](../../../tasks/TASK-005-proteomics-end-to-end-mixed-proteome/task.md)
- Run: [RUN-20261118-005](../../../runs/TASK-005-proteomics-end-to-end-mixed-proteome/RUN-20261118-005/run.json)
- Model: `discoveryrsi`.
- Historical execution status: `completed`; archive status: `historical_import`.
- Task request: `2026-11-18T10:52:35.301870Z`; completion response: `2026-11-18T11:15:45.794531Z` (UTC).
- Elapsed task time: 23m 10s (1390.492661 seconds). This includes retries and waits; it is not isolated analysis-script runtime.
- Original analysis code revision and exact resolved environment and runtime settings: not recovered.

## Inputs and recorded method

The [input manifest](../../../runs/TASK-005-proteomics-end-to-end-mixed-proteome/RUN-20261118-005/input_manifest.json) records the preserved repository dataset and checksum. The public record references the archived input rather than a private execution workspace.

- [task_input](../../../tasks/TASK-005-proteomics-end-to-end-mixed-proteome/proteinGroups.txt); SHA256: `d245d4dc5b7ccc1a75eb21d36d89ed3fd1ace01ca858bd8eef9d65e3cc1411ea`.

Processing settings and counts are preserved in the [historical analysis manifest](artifacts/run_manifest.json) and [saved analysis report](artifacts/analysis_report.txt). These are reported historical records, not a complete resolved runtime settings snapshot.

- **Filtering rule:** kept only protein groups with all six per-sample LFQ intensities present and positive (no missing, no zero); no imputation needed
- **Normalization method:** per-sample quantile normalization in log2 space: each sample's log intensities shifted so its median equals the overall matrix median; appropriate because the constant human fraction makes the majority of groups unchanged
- **Imputation method:** none
- **Test method:** two-sample Welch t-test on log2 LFQ intensities, H minus L
- **Processing order:** parse -> remove reverse/contaminant/site rows -> require complete positive measurements -> log2 transform -> quantile normalization -> Welch t-test -> BH FDR -> significant at adj_p < 0.05

Recorded numerical settings and counts:

| Field | Value |
| --- | ---: |
| `total_protein_groups` | 6694 |
| `removed_reverse` | 84 |
| `removed_contaminant` | 44 |
| `removed_only_identified_by_site` | 80 |
| `protein_groups_after_cleaning` | 6507 |
| `proteins_tested` | 4506 |
| `n_significant` | 3325 |
| `fdr_threshold` | 0.05 |

## Results and benchmark evaluation

Saved benchmark score: **0.3677 / 1**. The saved validation gate records **passed**. See the [complete historical evaluation report](evaluation/benchmark_results_run_2.json) for raw metrics, gate diagnostics, reference methods, and aggregation rules.

| Component | Saved score |
| --- | ---: |
| cleaning | 1.0000 |
| fdr | 0.0000 |
| detection | 0.0000 |
| ranking | 0.0195 |
| fold change | 0.7654 |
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

- [Run record](../../../runs/TASK-005-proteomics-end-to-end-mixed-proteome/RUN-20261118-005/run.json).
- [Input manifest](../../../runs/TASK-005-proteomics-end-to-end-mixed-proteome/RUN-20261118-005/input_manifest.json).
- [Script manifest](../../../runs/TASK-005-proteomics-end-to-end-mixed-proteome/RUN-20261118-005/script_manifest.json) (1 archived code files).
- [Execution/session evidence](../../../runs/TASK-005-proteomics-end-to-end-mixed-proteome/RUN-20261118-005/execution_evidence.json).
- [Result provenance](provenance.json).
- [Reconstructed execution event index](../../../runs/TASK-005-proteomics-end-to-end-mixed-proteome/RUN-20261118-005/logs/execution_events.jsonl); this is metadata from recorded messages, not raw terminal stdout/stderr.
