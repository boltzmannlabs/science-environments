# Results — TASK-004-proteomics-synthetic-protein-quantification / RUN-20261118-004

## Execution summary

- Task: [TASK-004-proteomics-synthetic-protein-quantification](../../../tasks/TASK-004-proteomics-synthetic-protein-quantification/task.md)
- Run: [RUN-20261118-004](../../../runs/TASK-004-proteomics-synthetic-protein-quantification/RUN-20261118-004/run.json)
- Model: `discoveryrsi`.
- Historical execution status: `completed`; archive status: `historical_import`.
- Task request: `2026-11-18T10:21:39.749939Z`; completion response: `2026-11-18T10:35:31.496540Z` (UTC).
- Elapsed task time: 13m 52s (831.746601 seconds). This includes retries and waits; it is not isolated analysis-script runtime.
- Original analysis code revision and exact resolved environment and runtime settings: not recovered.

## Inputs and recorded method

The [input manifest](../../../runs/TASK-004-proteomics-synthetic-protein-quantification/RUN-20261118-004/input_manifest.json) records the preserved repository dataset and checksum. The public record references the archived input rather than a private execution workspace.

- [task_input](../../../tasks/TASK-004-proteomics-synthetic-protein-quantification/peptide_intensities.csv); SHA256: `1ec132231f9b5c7cdb59e75b053cbd292acf73657548001121be1a01433a1334`.

Processing settings and counts are preserved in the [historical analysis manifest](artifacts/run_manifest.json) and [saved analysis report](artifacts/analysis_report.txt). These are reported historical records, not a complete resolved runtime settings snapshot.

- **Quantification method:** For each protein and each sample, the protein log2 abundance is the median of the log2-transformed intensities of all peptides uniquely matched to that protein. Peptides not observed in a sample (missing intensity) are naturally excluded from that sample's median; if no peptide is observed for a protein in a sample, the value is imputed with the protein's median across its observed samples.
- **Shared peptide handling:** Excluded: peptides whose Proteins field listed more than one protein ID (semicolon-separated) were not assigned to any single protein and were omitted from quantification.

Recorded numerical settings and counts:

| Field | Value |
| --- | ---: |
| `total_peptides` | 2525 |
| `unique_peptides` | 2338 |
| `shared_peptides` | 187 |
| `quantified_proteins` | 300 |

## Results and benchmark evaluation

Saved benchmark score: **0.3026 / 1**. The saved validation gate records **passed**. See the [complete historical evaluation report](evaluation/benchmark_results_run_2.json) for raw metrics, gate diagnostics, reference methods, and aggregation rules.

| Component | Saved score |
| --- | ---: |
| profile | 0.0000 |
| fold change | 0.1504 |
| bookkeeping | 1.0000 |

Historical output files:

- [analysis_report.txt](artifacts/analysis_report.txt).
- [protein_matrix_log2.csv](artifacts/protein_matrix_log2.csv).
- [run_manifest.json](artifacts/run_manifest.json).

## Validation, interpretation, and limits

This report was assembled during archive organization. Existing inputs, scripts, outputs, and evaluation files were linked and checksummed; no scientific analysis or evaluator was rerun. A saved gate pass does not independently establish scientific validity.

Scores use task-specific rubrics and can saturate at 1 when a reference standard is met or exceeded. They are not percentages of scientific correctness, and scores across different tasks are not directly interchangeable. Each run represents one historical execution. Model identifiers are documented in the execution evidence.

Historical filenames and extensions are retained. Provenance identifies each public artifact and its published checksum. Some report copies have sanitized input-path text; their original and published hashes are recorded separately.

Public script copies use repository-relative input defaults and a separate `work/` output workspace, with optional `PROTEOMICS_INPUT`, `PROTEOMICS_OUTPUT` and `PROTEOMICS_WORKDIR` overrides. Some executions were recovered as code cells with persistent interpreter state or intermediate-file dependencies. Review runtime dependencies before a future execution; keep the archived results unchanged.

## Reproducibility evidence

- [Run record](../../../runs/TASK-004-proteomics-synthetic-protein-quantification/RUN-20261118-004/run.json).
- [Input manifest](../../../runs/TASK-004-proteomics-synthetic-protein-quantification/RUN-20261118-004/input_manifest.json).
- [Script manifest](../../../runs/TASK-004-proteomics-synthetic-protein-quantification/RUN-20261118-004/script_manifest.json) (1 archived code files).
- [Execution/session evidence](../../../runs/TASK-004-proteomics-synthetic-protein-quantification/RUN-20261118-004/execution_evidence.json).
- [Result provenance](provenance.json).
- [Reconstructed execution event index](../../../runs/TASK-004-proteomics-synthetic-protein-quantification/RUN-20261118-004/logs/execution_events.jsonl); this is metadata from recorded messages, not raw terminal stdout/stderr.
