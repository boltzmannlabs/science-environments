# Results — TASK-002-proteomics-synthetic-normalization / RUN-20261111-002

## Execution summary

- Task: [TASK-002-proteomics-synthetic-normalization](../../../tasks/TASK-002-proteomics-synthetic-normalization/task.md)
- Run: [RUN-20261111-002](../../../runs/TASK-002-proteomics-synthetic-normalization/RUN-20261111-002/run.json)
- Model label: `gpt-6-sol`; recorded variants: `gpt-6-sol`.
- Historical execution status: `completed`; archive status: `historical_import`.
- Task request: `2026-11-11T11:36:06.029004Z`; completion response: `2026-11-11T11:40:11.402810Z` (UTC).
- Elapsed task time: 4m 05s (245.373806 seconds). This includes retries and waits; it is not isolated analysis-script runtime.
- Original analysis code revision and exact resolved environment and runtime settings: not recovered.

## Inputs and recorded method

The [input manifest](../../../runs/TASK-002-proteomics-synthetic-normalization/RUN-20261111-002/input_manifest.json) records the preserved repository dataset and checksum. The public record references the archived input rather than a private execution workspace.

- [task_input](../../../tasks/TASK-002-proteomics-synthetic-normalization/raw_protein_intensities.csv); SHA256: `e8e785b16422d63bca027db60b8efdd4fad9d8c96818d6c37fb82f24edb4a07b`.

Processing settings and counts are preserved in the [historical analysis manifest](artifacts/run_manifest.json) and [saved analysis report](artifacts/analysis_report.txt). These are reported historical records, not a complete resolved runtime settings snapshot.

- **Normalization method:** log2 median-of-ratios (subtract each sample's median protein-centered log2 intensity; offsets centered at their median)
- **Imputation method:** mean of the other two same-condition replicates on normalized log2 scale (median of two)
- **Processing order:** log2 -> estimate sample offsets from observed values -> normalize observed values -> impute missing values

Recorded numerical settings and counts:

| Field | Value |
| --- | ---: |
| `total_input_proteins` | 250 |
| `output_proteins` | 250 |
| `imputed_value_cells` | 29 |

## Results and benchmark evaluation

Saved benchmark score: **1.0000 / 1**. The saved validation gate records **passed**. See the [complete historical evaluation report](evaluation/benchmark_results_run_1.json) for raw metrics, gate diagnostics, reference methods, and aggregation rules.

| Component | Saved score |
| --- | ---: |
| integrity | 1.0000 |
| alignment | 1.0000 |
| accuracy | 1.0000 |
| biology | 1.0000 |
| imputation | 1.0000 |
| bookkeeping | 1.0000 |

Historical output files:

- [analysis_report.txt](artifacts/analysis_report.txt).
- [normalized_matrix_log2.csv](artifacts/normalized_matrix_log2.csv).
- [run_manifest.json](artifacts/run_manifest.json).

## Validation, interpretation, and limits

This report was assembled during archive organization. Existing inputs, scripts, outputs, and evaluation files were linked and checksummed; no scientific analysis or evaluator was rerun. A saved gate pass does not independently establish scientific validity.

Scores use task-specific rubrics and can saturate at 1 when a reference standard is met or exceeded. They are not percentages of scientific correctness, and scores across different tasks are not directly interchangeable. Each run represents one historical execution. Model identifiers are documented in the execution evidence.

Historical filenames and extensions are retained. Provenance identifies each public artifact and its published checksum. Some report copies have sanitized input-path text; their original and published hashes are recorded separately.

Public script copies use repository-relative input defaults and a separate `work/` output workspace, with optional `PROTEOMICS_INPUT`, `PROTEOMICS_OUTPUT` and `PROTEOMICS_WORKDIR` overrides. Some executions were recovered as code cells with persistent interpreter state or intermediate-file dependencies. Review runtime dependencies before a future execution; keep the archived results unchanged.

## Reproducibility evidence

- [Run record](../../../runs/TASK-002-proteomics-synthetic-normalization/RUN-20261111-002/run.json).
- [Input manifest](../../../runs/TASK-002-proteomics-synthetic-normalization/RUN-20261111-002/input_manifest.json).
- [Script manifest](../../../runs/TASK-002-proteomics-synthetic-normalization/RUN-20261111-002/script_manifest.json) (1 archived code files).
- [Execution/session evidence](../../../runs/TASK-002-proteomics-synthetic-normalization/RUN-20261111-002/execution_evidence.json).
- [Result provenance](provenance.json).
- [Reconstructed execution event index](../../../runs/TASK-002-proteomics-synthetic-normalization/RUN-20261111-002/logs/execution_events.jsonl); this is metadata from recorded messages, not raw terminal stdout/stderr.
