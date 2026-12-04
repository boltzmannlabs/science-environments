# Results — TASK-001-proteomics-synthetic-imputation / RUN-20261111-001

## Execution summary

- Task: [TASK-001-proteomics-synthetic-imputation](../../../tasks/TASK-001-proteomics-synthetic-imputation/task.md)
- Run: [RUN-20261111-001](../../../runs/TASK-001-proteomics-synthetic-imputation/RUN-20261111-001/run.json)
- Model label: `gpt-6-sol`; recorded variants: `gpt-6-sol`.
- Historical execution status: `completed`; archive status: `historical_import`.
- Task request: `2026-11-11T10:43:45.626769Z`; completion response: `2026-11-11T10:48:33.872962Z` (UTC).
- Elapsed task time: 4m 48s (288.246193 seconds). This includes retries and waits; it is not isolated analysis-script runtime.
- Original analysis code revision and exact resolved environment and runtime settings: not recovered.

## Inputs and recorded method

The [input manifest](../../../runs/TASK-001-proteomics-synthetic-imputation/RUN-20261111-001/input_manifest.json) records the preserved repository dataset and checksum. The public record references the archived input rather than a private execution workspace.

- [task_input](../../../tasks/TASK-001-proteomics-synthetic-imputation/raw_protein_intensities.csv); SHA256: `0eca9abd4278a6e0f086bb96d15b659b6b882c01caba9611cd8a4c604c0a99df`.

Processing settings and counts are preserved in the [historical analysis manifest](artifacts/run_manifest.json) and [saved analysis report](artifacts/analysis_report.txt). These are reported historical records, not a complete resolved runtime settings snapshot.

- **Filter rule:** Retain protein rows with at least 3 of 6 positive, finite observed intensities; exclude rows with 1-2 values as excessive_missing_values and rows with 0 values as no_valid_values.
- **Imputation method:** Log2 scale: for a missing replicate with >=1 observed in its condition, impute mean(observed log2 intensities in same condition) - 0.15; if all 3 in that condition are absent, impute mean(observed log2 intensities in other condition) - 0.70. Observed values unchanged beyond log2; no random draws.

Recorded numerical settings and counts:

| Field | Value |
| --- | ---: |
| `total_input_proteins` | 215 |
| `retained_proteins` | 182 |
| `excluded_proteins` | 33 |
| `imputed_value_cells` | 140 |

## Results and benchmark evaluation

Saved benchmark score: **1.0000 / 1**. The saved validation gate records **passed**. See the [complete historical evaluation report](evaluation/benchmark_results_run_1.json) for raw metrics, gate diagnostics, reference methods, and aggregation rules.

| Component | Saved score |
| --- | ---: |
| integrity | 1.0000 |
| bookkeeping | 1.0000 |
| qc | 1.0000 |
| imputation | 1.0000 |

Historical output files:

- [analysis_report.txt](artifacts/analysis_report.txt).
- [imputed_matrix_log2.csv](artifacts/imputed_matrix_log2.csv).
- [protein_qc.csv](artifacts/protein_qc.csv).
- [run_manifest.json](artifacts/run_manifest.json).

## Validation, interpretation, and limits

This report was assembled during archive organization. Existing inputs, scripts, outputs, and evaluation files were linked and checksummed; no scientific analysis or evaluator was rerun. A saved gate pass does not independently establish scientific validity.

Scores use task-specific rubrics and can saturate at 1 when a reference standard is met or exceeded. They are not percentages of scientific correctness, and scores across different tasks are not directly interchangeable. Each run represents one historical execution. Model identifiers are documented in the execution evidence.

Historical filenames and extensions are retained. Provenance identifies each public artifact and its published checksum. Some report copies have sanitized input-path text; their original and published hashes are recorded separately.

Public script copies use repository-relative input defaults and a separate `work/` output workspace, with optional `PROTEOMICS_INPUT`, `PROTEOMICS_OUTPUT` and `PROTEOMICS_WORKDIR` overrides. Some executions were recovered as code cells with persistent interpreter state or intermediate-file dependencies. Review runtime dependencies before a future execution; keep the archived results unchanged.

## Reproducibility evidence

- [Run record](../../../runs/TASK-001-proteomics-synthetic-imputation/RUN-20261111-001/run.json).
- [Input manifest](../../../runs/TASK-001-proteomics-synthetic-imputation/RUN-20261111-001/input_manifest.json).
- [Script manifest](../../../runs/TASK-001-proteomics-synthetic-imputation/RUN-20261111-001/script_manifest.json) (1 archived code files).
- [Execution/session evidence](../../../runs/TASK-001-proteomics-synthetic-imputation/RUN-20261111-001/execution_evidence.json).
- [Result provenance](provenance.json).
- [Reconstructed execution event index](../../../runs/TASK-001-proteomics-synthetic-imputation/RUN-20261111-001/logs/execution_events.jsonl); this is metadata from recorded messages, not raw terminal stdout/stderr.
