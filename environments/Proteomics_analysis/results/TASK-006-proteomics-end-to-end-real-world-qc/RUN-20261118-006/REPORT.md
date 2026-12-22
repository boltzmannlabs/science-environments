# Results — TASK-006-proteomics-end-to-end-real-world-qc / RUN-20261118-006

## Execution summary

- Task: [TASK-006-proteomics-end-to-end-real-world-qc](../../../tasks/TASK-006-proteomics-end-to-end-real-world-qc/task.md)
- Run: [RUN-20261118-006](../../../runs/TASK-006-proteomics-end-to-end-real-world-qc/RUN-20261118-006/run.json)
- Model: `discoveryrsi`.
- Historical execution status: `completed`; archive status: `historical_import`.
- Task request: `2026-11-18T11:39:33.835824Z`; completion response: `2026-11-18T12:01:17.199859Z` (UTC).
- Elapsed task time: 21m 43s (1303.364035 seconds). This includes retries and waits; it is not isolated analysis-script runtime.
- Original analysis code revision and exact resolved environment and runtime settings: not recovered.

Timing qualifications:

- {"type": "interruption_until_user_resume", "seconds": 430.016442, "source_message_ids": [196, 197], "elapsed_excluding_this_pause_seconds": 873.347593}

## Inputs and recorded method

The [input manifest](../../../runs/TASK-006-proteomics-end-to-end-real-world-qc/RUN-20261118-006/input_manifest.json) records the preserved repository dataset and checksum. The public record references the archived input rather than a private execution workspace.

- [task_input](../../../tasks/TASK-006-proteomics-end-to-end-real-world-qc/proteinGroups.txt); SHA256: `2b38dc90e2a0302e90eba8256974b52cfb5957068cbd2bd21379ff158bfb30f0`.

Processing settings and counts are preserved in the [historical analysis manifest](artifacts/run_manifest.json) and [saved analysis report](artifacts/analysis_report.txt). These are reported historical records, not a complete resolved runtime settings snapshot.

- **Filtering rule:** removed Reverse, Contaminant and Only-identified-by-site rows; then complete-case filter requiring positive LFQ intensity in all 8 samples
- **Normalization method:** median normalization: per-sample median of log2 intensities centered to the overall median
- **Imputation method:** none (complete-case filtering)
- **Test method:** Welch two-sample t-test on per-protein sample means of log2 LFQ intensity, H minus L; Benjamini-Hochberg adjustment
- **Processing order:** flag removal -> complete-case filter -> log2 -> median normalization -> Welch t-test -> BH correction

Recorded numerical settings and counts:

| Field | Value |
| --- | ---: |
| `total_protein_groups` | 6694 |
| `removed_reverse` | 84 |
| `removed_contaminant` | 44 |
| `removed_only_identified_by_site` | 80 |
| `protein_groups_after_cleaning` | 6507 |
| `proteins_tested` | 2476 |
| `n_significant` | 37 |
| `fdr_threshold` | 0.05 |

## Results and benchmark evaluation

Saved benchmark score: **0.1576 / 1**. The saved validation gate records **passed**. See the [complete historical evaluation report](evaluation/benchmark_results_run_2.json) for raw metrics, gate diagnostics, reference methods, and aggregation rules.

| Component | Saved score |
| --- | ---: |
| fault handling | 0.0000 |
| fdr | 0.0000 |
| detection | 0.0000 |
| ranking | 0.0000 |
| fold change | 0.5760 |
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

- [Run record](../../../runs/TASK-006-proteomics-end-to-end-real-world-qc/RUN-20261118-006/run.json).
- [Input manifest](../../../runs/TASK-006-proteomics-end-to-end-real-world-qc/RUN-20261118-006/input_manifest.json).
- [Script manifest](../../../runs/TASK-006-proteomics-end-to-end-real-world-qc/RUN-20261118-006/script_manifest.json) (2 archived code files).
- [Execution/session evidence](../../../runs/TASK-006-proteomics-end-to-end-real-world-qc/RUN-20261118-006/execution_evidence.json).
- [Result provenance](provenance.json).
- [Reconstructed execution event index](../../../runs/TASK-006-proteomics-end-to-end-real-world-qc/RUN-20261118-006/logs/execution_events.jsonl); this is metadata from recorded messages, not raw terminal stdout/stderr.
