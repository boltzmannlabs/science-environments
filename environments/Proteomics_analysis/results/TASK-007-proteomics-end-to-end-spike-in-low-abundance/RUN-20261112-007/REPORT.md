# Results — TASK-007-proteomics-end-to-end-spike-in-low-abundance / RUN-20261112-007

## Execution summary

- Task: [TASK-007-proteomics-end-to-end-spike-in-low-abundance](../../../tasks/TASK-007-proteomics-end-to-end-spike-in-low-abundance/task.md)
- Run: [RUN-20261112-007](../../../runs/TASK-007-proteomics-end-to-end-spike-in-low-abundance/RUN-20261112-007/run.json)
- Model label: `gpt-6-sol`; recorded variants: `gpt-6-sol`.
- Historical execution status: `completed`; archive status: `historical_import`.
- Task request: `2026-11-12T18:43:24.340264Z`; completion response: `2026-11-12T18:49:00.468415Z` (UTC).
- Elapsed task time: 5m 36s (336.128151 seconds). This includes retries and waits; it is not isolated analysis-script runtime.
- Original analysis code revision and exact resolved environment and runtime settings: not recovered.

## Inputs and recorded method

The [input manifest](../../../runs/TASK-007-proteomics-end-to-end-spike-in-low-abundance/RUN-20261112-007/input_manifest.json) records the preserved repository dataset and checksum. The public record references the archived input rather than a private execution workspace.

- [task_input](../../../tasks/TASK-007-proteomics-end-to-end-spike-in-low-abundance/proteinGroups.txt); SHA256: `6c82c8dff514bc629ebe22a05a96848f8d3ced0086247ec08f80d33d78803b8d`.

Processing settings and counts are preserved in the [historical analysis manifest](artifacts/run_manifest.json) and [saved analysis report](artifacts/analysis_report.txt). These are reported historical records, not a complete resolved runtime settings snapshot.

- **Filtering rule:** Remove union of MaxQuant Reverse, Potential contaminant and Only identified by site (+). For tests require >=2 positive LFQ values per condition. Additionally assess complete 3/0 or 0/3 detection patterns separately; remaining rows not assessed.
- **Normalization method:** Log2 transform positive LFQ intensities, then subtract per-sample median among non-UPS groups detected in at least 24 of 27 runs; add grand median of sample medians. Reference selected independently of contrast outcomes.
- **Missing value strategy:** Treat zero LFQ intensities as undetected (NaN), not measured zeros; never impute. Tests use observed replicates only. Presence-only results have empty numeric fields.
- **Test method:** Two-sided independent-groups pooled-variance t test with inverse-chi-square empirical-Bayes variance moderation fit independently per contrast via residual-log-variance moments; BH adjustment within each contrast over all tested groups. Significant if adjusted p<=0.05 AND absolute log2 fold change >=1.
- **Processing order:** Read original TSV -> remove union of three MaxQuant flags -> map zero LFQ values to missing -> identify stable non-UPS reference by global detection count -> log2 transform -> sample-median normalize -> per contrast assess replicate detection -> moderated t tests where >=2 per condition -> BH-adjust tests and apply FC cutoff -> assess disjoint complete presence/absence cases with high-dose detection QC -> write and validate artifacts.

- **Presence/absence rule:** In either-direction 3/0 detections assess as presence_absence, with significant positive-direction call only if higher group detected in all 3, lower group absent in all 3, AND detected in all 3 replicates at each 12500, 25000, 50000 amol (external levels used only for detection reliability QC); reverse 0/3 and failed QC remain not significant. Presence calls have no numeric FC/p and are not included in BH family; their empirical FDR is not guaranteed by the stated test threshold.

Recorded numerical settings and counts:

| Field | Value |
| --- | ---: |
| `total_protein_groups` | 1115 |
| `removed_reverse` | 11 |
| `removed_contaminant` | 10 |
| `removed_only_identified_by_site` | 21 |
| `protein_groups_after_cleaning` | 1074 |
| `fdr_threshold` | 0.05 |
| `fold_change_cutoff` | 1.0 |

## Results and benchmark evaluation

Saved benchmark score: **0.9923 / 1**. The saved validation gate records **passed**. See the [complete historical evaluation report](evaluation/benchmark_results_run_1.json) for raw metrics, gate diagnostics, reference methods, and aggregation rules.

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

- [Run record](../../../runs/TASK-007-proteomics-end-to-end-spike-in-low-abundance/RUN-20261112-007/run.json).
- [Input manifest](../../../runs/TASK-007-proteomics-end-to-end-spike-in-low-abundance/RUN-20261112-007/input_manifest.json).
- [Script manifest](../../../runs/TASK-007-proteomics-end-to-end-spike-in-low-abundance/RUN-20261112-007/script_manifest.json) (3 archived code files).
- [Execution/session evidence](../../../runs/TASK-007-proteomics-end-to-end-spike-in-low-abundance/RUN-20261112-007/execution_evidence.json).
- [Result provenance](provenance.json).
- [Reconstructed execution event index](../../../runs/TASK-007-proteomics-end-to-end-spike-in-low-abundance/RUN-20261112-007/logs/execution_events.jsonl); this is metadata from recorded messages, not raw terminal stdout/stderr.
