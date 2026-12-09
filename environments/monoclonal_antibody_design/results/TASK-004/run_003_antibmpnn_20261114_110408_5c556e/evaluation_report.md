# Evaluation report — TASK-004 / run_003_antibmpnn_20261114_110408_5c556e

- **Task ID:** `TASK-004` (`task_004_lcat_reference_fab_cdrh3_reconstruction`)
- **Run ID:** `run_003_antibmpnn_20261114_110408_5c556e`
- **Machine-readable record:** [`evaluation.json`](evaluation.json)
- **Evaluation method:** `AI` (rubric-grounded AI scoring from archived repository evidence)
- **Evaluator:** `Nagajyothi12345`
- **Evaluation status:** `completed` — means all four stages were assessed from available repository evidence (no `null` stage scores), **even when the underlying scientific execution was `partial` or failed**. It does **not** imply that the underlying scientific run completed successfully.
- **Underlying run execution status:** `completed` (from [`provenance.json`](provenance.json); record kind: `scientific_execution_archive`)

## Score summary

| Stage | Classification | Label | Regression (0–10) | Score justification |
|---|---:|---|---:|---|
| `hypothesis_generation` | 1 | Valid | 8.5 | Sequence-only hypothesis with declared non-comparable structural endpoints |
| `workflow_planning` | 1 | Correct | 8.5 | Fallback rule for submission failure; model-score freeze |
| `workflow_execution` | 1 | Successful | 8.0 | Insertion-code rejection recovered; second job succeeded, checks passed |
| `outcome` | 1 | Accepted | 8.0 | Highest AAR evidenced; declared sequence-design control, not reconstruction |

## Run context

**Record 3**  Completed sequence-only route · normal agent.
**Chat-to-result support**  Yes · record 11.

## 1. Hypothesis generation — Valid (`classification: 1`, `regression: 8.5/10`)

**Score justification:** Sequence-only hypothesis with declared non-comparable structural endpoints

**Evidence & limitations:** Cited: [task definition](../../../tasks/TASK-004-lcat-reference-fab-cdrh3-reconstruction/task.md), [benchmark definition](../../../benchmark/definitions/TASK-004/reference.md), [workflow record](../../../runs/TASK-004/run_003_antibmpnn_20261114_110408_5c556e/workflow.md), [execution log (`agent_scientist_log.md`)](../../../runs/TASK-004/run_003_antibmpnn_20261114_110408_5c556e/logs/agent_scientist_log.md), [scientific report](scientific_report.md). Limitations: All primary stage artifacts are present in the repository.

AntiBMPNN fixed-backbone sequence design on the native 5BV7 backbone with H3 masked to glycine was expected to recover the native H3 sequence better than the structure-generating tracks.

The hypothesis was that inverse folding on the exact native backbone (H3 sequence masked, backbone retained) would give the highest sequence recovery of the four tracks because the geometry is fixed, making AAR and CAAR the only informative endpoints while structural metrics are trivially native by construction. The run was the user-authorized declared native-backbone variant on the Boltzmann platform (priority 1 tool); structural endpoints were labelled not-comparable rather than reported as reconstruction.

## 2. Workflow planning — Correct (`classification: 1`, `regression: 8.5/10`)

**Score justification:** Fallback rule for submission failure; model-score freeze

**Evidence & limitations:** Cited: [run configuration](../../../config/tasks/TASK-004/run_003_antibmpnn_20261114_110408_5c556e.json), [workflow record](../../../runs/TASK-004/run_003_antibmpnn_20261114_110408_5c556e/workflow.md), [input manifest](../../../runs/TASK-004/run_003_antibmpnn_20261114_110408_5c556e/input_manifest.json), [run code (`rebuild_antibmpnn_models.py`)](../../../runs/TASK-004/run_003_antibmpnn_20261114_110408_5c556e/code/rebuild_antibmpnn_models.py), [execution log (`agent_scientist_log.md`)](../../../runs/TASK-004/run_003_antibmpnn_20261114_110408_5c556e/logs/agent_scientist_log.md). Limitations: All primary stage artifacts are present in the repository.

The workflow was Boltzmann-platform AntiBMPNN with H3 masked to a GLY backbone-only input, model-score freezing, and the authors' evaluator with structural metrics labelled by-construction.

Stage 1 prepared the 5BV7 input with the H3 sequence masked to glycine and the backbone kept (H3 length 19 verified). Stage 2 submitted AntiBMPNN on the Boltzmann platform; the first submission failed on IMGT insertion codes, a bounded recovery renumbered sequentially, and the second submission (job 6af884b7239a6b9f38bec1e5) succeeded in 98 s at 1 billing unit, with the fallback recorded. Stage 3 generated 32 sequences frozen by the tool's own model score (rank-1 5bv7_abmpnn_008) and verified the framework and light-chain identities and loop length. Stage 4 scored with the authors' evaluator and wrote metrics.csv, candidates.csv, shortlist.csv, sequences.fasta and the benchmark comparison.

## 3. Workflow execution — Successful (`classification: 1`, `regression: 8.0/10`)

**Score justification:** Insertion-code rejection recovered; second job succeeded, checks passed

**Evidence & limitations:** Cited: [provenance record](provenance.json), [execution log (`agent_scientist_log.md`)](../../../runs/TASK-004/run_003_antibmpnn_20261114_110408_5c556e/logs/agent_scientist_log.md), [execution log (`execution_summary.md`)](../../../runs/TASK-004/run_003_antibmpnn_20261114_110408_5c556e/logs/execution_summary.md), [run code (`rebuild_antibmpnn_models.py`)](../../../runs/TASK-004/run_003_antibmpnn_20261114_110408_5c556e/code/rebuild_antibmpnn_models.py), [result package report](REPORT.md). Limitations: All primary stage artifacts are present in the repository.

AntiBMPNN returned 32 H3 sequences on the native backbone after an insertion-code submission failure and recovery, scoring AAR 0.5526 with rank-1 0.5789.

The first platform submission was rejected for IMGT insertion codes; sequential renumbering produced a second accepted job (6af884b7239a6b9f38bec1e5, Success, 98 s, 1 billing unit), both documented as fallback records. The 32 sequences passed the framework and light-chain identity and 19-residue length checks; means were AAR 0.5526 (SD 0.0671) and CAAR 0.3542, with the frozen rank-1 5bv7_abmpnn_008 at AAR 0.5789 and CAAR 0.3333. Structural metrics were by-construction trivial (fixed backbone) and explicitly labelled not-comparable; the task bundle later carried 32 AntiBMPNN FASTA records and the later specialist re-verification (8 sequences) scored AAR 0.2566 because it used a different masked input.

## 4. Outcome — Accepted (`classification: 1`, `regression: 8.0/10`)

**Score justification:** Highest AAR evidenced; declared sequence-design control, not reconstruction

**Evidence & limitations:** Cited: [result package report](REPORT.md), [scientific report](scientific_report.md), [provenance record](provenance.json), [shortlist](shortlist.csv), [candidates table](candidates.csv), [metrics table](metrics.csv), [benchmark comparison (`agent_scientist_vs_reference.md`)](../../../benchmark/evaluation/TASK-004/comparisons/agent_scientist_vs_reference.md). Limitations: All primary stage artifacts are present in the repository.

The fixed-backbone track gave the highest sequence recovery of the four routes (AAR 0.5526, rank-1 0.5789, CAAR 0.3542) against the published AAR 0.4234, with structural endpoints not-comparable by construction.

The recorded means were AAR 0.5526 and CAAR 0.3542 against published 60-case means of 0.4234 and 0.2824, and the rank-1 candidate reached AAR 0.5789. Because the backbone was the native one, TMscore, lDDT, RMSD and DockQ carry no reconstruction information for this track and were not reported as such. The isolation is relaxed relative to pose-blind reconstruction (the design saw native geometry), so the run is a sequence-design control rather than a reconstruction. Not established: any pose-blind reconstruction from AntiBMPNN, comparability of structural metrics across tracks, and DockQ v2.

## Supporting repository evidence

- [Task definition](../../../tasks/TASK-004-lcat-reference-fab-cdrh3-reconstruction/task.md)
- [Benchmark definition](../../../benchmark/definitions/TASK-004/reference.md)
- [Run configuration](../../../config/tasks/TASK-004/run_003_antibmpnn_20261114_110408_5c556e.json)
- [Workflow record](../../../runs/TASK-004/run_003_antibmpnn_20261114_110408_5c556e/workflow.md)
- [Input manifest](../../../runs/TASK-004/run_003_antibmpnn_20261114_110408_5c556e/input_manifest.json)
- [Execution log (`agent_scientist_log.md`)](../../../runs/TASK-004/run_003_antibmpnn_20261114_110408_5c556e/logs/agent_scientist_log.md)
- [Execution log (`execution_summary.md`)](../../../runs/TASK-004/run_003_antibmpnn_20261114_110408_5c556e/logs/execution_summary.md)
- [Run code (`rebuild_antibmpnn_models.py`)](../../../runs/TASK-004/run_003_antibmpnn_20261114_110408_5c556e/code/rebuild_antibmpnn_models.py)
- [Run code (`score_runs23_final.py`)](../../../runs/TASK-004/run_003_antibmpnn_20261114_110408_5c556e/code/score_runs23_final.py)
- [Result package report](REPORT.md)
- [Scientific report](scientific_report.md)
- [Provenance record](provenance.json)
- [Shortlist](shortlist.csv)
- [Candidates table](candidates.csv)
- [Metrics table](metrics.csv)
- [Benchmark comparison](benchmark_comparison.csv)
- [Archived run metadata](run.json)
- [Task benchmark comparison (`agent_scientist_vs_reference.md`)](../../../benchmark/evaluation/TASK-004/comparisons/agent_scientist_vs_reference.md)
- [Task benchmark comparison (`agent_scientist_vs_specialist.md`)](../../../benchmark/evaluation/TASK-004/comparisons/agent_scientist_vs_specialist.md)
- [Task benchmark comparison (`specialist_vs_reference.md`)](../../../benchmark/evaluation/TASK-004/comparisons/specialist_vs_reference.md)
