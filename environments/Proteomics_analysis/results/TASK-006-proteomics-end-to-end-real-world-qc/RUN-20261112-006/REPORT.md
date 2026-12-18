# Results — TASK-006-proteomics-end-to-end-real-world-qc / RUN-20261112-006

## Execution summary

- Task: [TASK-006-proteomics-end-to-end-real-world-qc](../../../tasks/TASK-006-proteomics-end-to-end-real-world-qc/task.md)
- Run: [RUN-20261112-006](../../../runs/TASK-006-proteomics-end-to-end-real-world-qc/RUN-20261112-006/run.json)
- Model label: `gpt-6-sol`; recorded variants: `gpt-6-sol`.
- Historical execution status: `completed`; archive status: `historical_import`.
- Task request: `2026-11-12T12:34:05.473949Z`; completion response: `2026-11-12T12:38:06.801412Z` (UTC).
- Elapsed task time: 4m 01s (241.327463 seconds). This includes retries and waits; it is not isolated analysis-script runtime.
- Original analysis code revision and exact resolved environment and runtime settings: not recovered.

## Inputs and recorded method

The [input manifest](../../../runs/TASK-006-proteomics-end-to-end-real-world-qc/RUN-20261112-006/input_manifest.json) records the preserved repository dataset and checksum. The public record references the archived input rather than a private execution workspace.

- [task_input](../../../tasks/TASK-006-proteomics-end-to-end-real-world-qc/proteinGroups.txt); SHA256: `2b38dc90e2a0302e90eba8256974b52cfb5957068cbd2bd21379ff158bfb30f0`.

Processing settings and counts are preserved in the [historical analysis manifest](artifacts/run_manifest.json) and [saved analysis report](artifacts/analysis_report.txt). These are reported historical records, not a complete resolved runtime settings snapshot.

- **Filtering rule:** Flagged decoy/reverse, contaminant or only-identified-by-site rows removed; zero LFQ treated as missing; >=2 positive measurements in each of the reassigned L and H conditions; no peptide-count cutoff.
- **Normalization method:** Log2 LFQ followed by per-sample additive offsets: median over human-annotated proteins detected in >=5 of 6 used samples of (log2 LFQ minus within-protein across-sample median); offsets median-centered and subtracted. Human protein amount is invariant by design.
- **Imputation method:** None; available-case means and t tests on proteins observed in >=2 samples of each condition.
- **Test method:** Independent two-sided pooled-variance Student t-test on normalized log2 LFQ H vs L, with available replicates (2-3 each); Benjamini-Hochberg across all tested protein groups, significant if adjusted p < 0.05.
- **Processing order:** Inspect flagged hits, species ratios, detection, run outliers and duplicate profiles; remove three types of flagged rows; reassign L3 to H and H3 to L using E. coli/human ratios; exclude duplicate L4 and failed H4; set nonpositive LFQ missing, log2-transform; human-anchor normalize; retain >=2 observed in each condition; H-L sample means and two-sided pooled t test; BH adjustment and significance call.

Recorded numerical settings and counts:

| Field | Value |
| --- | ---: |
| `total_protein_groups` | 6694 |
| `removed_reverse` | 84 |
| `removed_contaminant` | 44 |
| `removed_only_identified_by_site` | 80 |
| `protein_groups_after_cleaning` | 6507 |
| `proteins_tested` | 5019 |
| `n_significant` | 1529 |
| `fdr_threshold` | 0.05 |

## Results and benchmark evaluation

Saved benchmark score: **0.8434 / 1**. The saved validation gate records **passed**. See the [complete historical evaluation report](evaluation/benchmark_results_run_1.json) for raw metrics, gate diagnostics, reference methods, and aggregation rules.

| Component | Saved score |
| --- | ---: |
| fault handling | 1.0000 |
| fdr | 0.6507 |
| detection | 0.5979 |
| ranking | 0.7628 |
| fold change | 0.9994 |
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

- [Run record](../../../runs/TASK-006-proteomics-end-to-end-real-world-qc/RUN-20261112-006/run.json).
- [Input manifest](../../../runs/TASK-006-proteomics-end-to-end-real-world-qc/RUN-20261112-006/input_manifest.json).
- [Script manifest](../../../runs/TASK-006-proteomics-end-to-end-real-world-qc/RUN-20261112-006/script_manifest.json) (1 archived code files).
- [Execution/session evidence](../../../runs/TASK-006-proteomics-end-to-end-real-world-qc/RUN-20261112-006/execution_evidence.json).
- [Result provenance](provenance.json).
- [Reconstructed execution event index](../../../runs/TASK-006-proteomics-end-to-end-real-world-qc/RUN-20261112-006/logs/execution_events.jsonl); this is metadata from recorded messages, not raw terminal stdout/stderr.
