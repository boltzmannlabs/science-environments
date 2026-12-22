# Results — TASK-007-proteomics-end-to-end-spike-in-low-abundance / RUN-20261118-007

## Execution summary

- Task: [TASK-007-proteomics-end-to-end-spike-in-low-abundance](../../../tasks/TASK-007-proteomics-end-to-end-spike-in-low-abundance/task.md)
- Run: [RUN-20261118-007](../../../runs/TASK-007-proteomics-end-to-end-spike-in-low-abundance/RUN-20261118-007/run.json)
- Model: `discoveryrsi`.
- Historical execution status: `completed`; archive status: `historical_import`.
- Task request: `2026-11-18T12:25:45.947981Z`; completion response: `2026-11-18T13:28:15.772272Z` (UTC).
- Elapsed task time: 62m 30s (3749.824291 seconds). This includes retries and waits; it is not isolated analysis-script runtime.
- Original analysis code revision and exact resolved environment and runtime settings: not recovered.

## Inputs and recorded method

The [input manifest](../../../runs/TASK-007-proteomics-end-to-end-spike-in-low-abundance/RUN-20261118-007/input_manifest.json) records the preserved repository dataset and checksum. The public record references the archived input rather than a private execution workspace.

- [task_input](../../../tasks/TASK-007-proteomics-end-to-end-spike-in-low-abundance/proteinGroups.txt); SHA256: `6c82c8dff514bc629ebe22a05a96848f8d3ced0086247ec08f80d33d78803b8d`.

Processing settings and counts are preserved in the [historical analysis manifest](artifacts/run_manifest.json) and [saved analysis report](artifacts/analysis_report.txt). These are reported historical records, not a complete resolved runtime settings snapshot.

- **Filtering rule:** Removed rows flagged Reverse=Yes, Potential contaminant=Yes, or Only identified by site=Yes
- **Normalization method:** None (constant yeast amount and controlled UPS1 spike-in; sample medians inspected as QC only)
- **Missing value strategy:** No imputation. Proteins detected in all 6 replicates of a contrast (3 per amount) are tested with a t-test; other proteins are handled by a one-sided presence/absence rule
- **Test method:** Two-sample Welch t-test on log2 LFQ intensities (3 vs 3 replicates), BH adjustment within each contrast, FDR cutoff 0.05
- **Processing order:** read -> clean (decoy/contaminant/site flags) -> QC medians and missingness -> log2 transform -> contrast-wise two-sample t-test with BH correction for fully detected proteins -> one-sided presence/absence rule for the rest

- **Presence/absence rule:** Detected in all 3 replicates of the higher amount and missing in at least one replicate of the lower -> significant up. The reverse pattern (present at lower, absent at higher) is not called: in this concentration-dependent spike-in it is an expected detection artifact, not a decrease. Mixed detection within an amount is not called.

Recorded numerical settings and counts:

| Field | Value |
| --- | ---: |
| `total_protein_groups` | 1115 |
| `removed_reverse` | 0 |
| `removed_contaminant` | 0 |
| `removed_only_identified_by_site` | 0 |
| `protein_groups_after_cleaning` | 1115 |
| `fdr_threshold` | 0.05 |

## Results and benchmark evaluation

Saved benchmark score: **0.2541 / 1**. The saved validation gate records **passed**. See the [complete historical evaluation report](evaluation/benchmark_results_run_2.json) for raw metrics, gate diagnostics, reference methods, and aggregation rules.

| Component | Saved score |
| --- | ---: |
| cleaning | 1.0000 |
| bookkeeping | 1.0000 |

Contrast-specific results are included in the linked evaluation JSON.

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

- [Run record](../../../runs/TASK-007-proteomics-end-to-end-spike-in-low-abundance/RUN-20261118-007/run.json).
- [Input manifest](../../../runs/TASK-007-proteomics-end-to-end-spike-in-low-abundance/RUN-20261118-007/input_manifest.json).
- [Script manifest](../../../runs/TASK-007-proteomics-end-to-end-spike-in-low-abundance/RUN-20261118-007/script_manifest.json) (1 archived code files).
- [Execution/session evidence](../../../runs/TASK-007-proteomics-end-to-end-spike-in-low-abundance/RUN-20261118-007/execution_evidence.json).
- [Result provenance](provenance.json).
- [Reconstructed execution event index](../../../runs/TASK-007-proteomics-end-to-end-spike-in-low-abundance/RUN-20261118-007/logs/execution_events.jsonl); this is metadata from recorded messages, not raw terminal stdout/stderr.
