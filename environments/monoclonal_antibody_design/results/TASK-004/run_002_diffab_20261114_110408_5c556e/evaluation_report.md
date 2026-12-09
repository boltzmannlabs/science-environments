# Evaluation report — TASK-004 / run_002_diffab_20261114_110408_5c556e

- **Task ID:** `TASK-004` (`task_004_lcat_reference_fab_cdrh3_reconstruction`)
- **Run ID:** `run_002_diffab_20261114_110408_5c556e`
- **Machine-readable record:** [`evaluation.json`](evaluation.json)
- **Evaluation method:** `AI` (rubric-grounded AI scoring from archived repository evidence)
- **Evaluator:** `Nagajyothi12345`
- **Evaluation status:** `completed` — means all four stages were assessed from available repository evidence (no `null` stage scores), **even when the underlying scientific execution was `partial` or failed**. It does **not** imply that the underlying scientific run completed successfully.
- **Underlying run execution status:** `completed` (from [`provenance.json`](provenance.json); record kind: `scientific_execution_archive`)

## Score summary

| Stage | Classification | Label | Regression (0–10) | Score justification |
|---|---:|---|---:|---|
| `hypothesis_generation` | 1 | Valid | 8.5 | Declared protocol difference up front; run_001 comparator named |
| `workflow_planning` | 1 | Correct | 8.5 | Freeze ordering, grafting stage, native-vs-native evaluator control |
| `workflow_execution` | 1 | Successful | 8.0 | Three bugs fixed; all 64 candidates rescored after DockQ fix |
| `outcome` | 1 | Accepted | 7.5 | Pose-conditioned results honestly below AbFlow sequence recovery |

## Run context

**Record 2**  Completed pose-conditioned route · normal agent.
**Chat-to-result support**  Yes · record 11.

## 1. Hypothesis generation — Valid (`classification: 1`, `regression: 8.5/10`)

**Score justification:** Declared protocol difference up front; run_001 comparator named

**Evidence & limitations:** Cited: [task definition](../../../tasks/TASK-004-lcat-reference-fab-cdrh3-reconstruction/task.md), [benchmark definition](../../../benchmark/definitions/TASK-004/reference.md), [workflow record](../../../runs/TASK-004/run_002_diffab_20261114_110408_5c556e/workflow.md), [execution log (`agent_scientist_log.md`)](../../../runs/TASK-004/run_002_diffab_20261114_110408_5c556e/logs/agent_scientist_log.md), [scientific report](scientific_report.md). Limitations: All primary stage artifacts are present in the repository.

DiffAb pose-conditioned H3 codesign, given the native-complex context, was expected to reconstruct the 5BV7 CDR-H3 sequence and backbone better than the pose-blind AbFlow track.

The hypothesis was that DiffAb (codesign_single.pt on H_CDR3), conditioned on the native 5BV7 complex with the H3 sequence and structure jointly sampled, would produce 32 unique 19-residue H3s whose sequence recovery and H3 placement (in-place RMSD, DockQ) exceed run_001's pose-blind AbFlow numbers. The protocol difference (pose-conditioned versus pose-blind) was declared up front and the numbers were never merged with the pose-blind track. DiffAb ran locally because no Boltzmann or ToolUniverse equivalent existed; the comparators were run_001 and the published aggregate.

## 2. Workflow planning — Correct (`classification: 1`, `regression: 8.5/10`)

**Score justification:** Freeze ordering, grafting stage, native-vs-native evaluator control

**Evidence & limitations:** Cited: [run configuration](../../../config/tasks/TASK-004/run_002_diffab_20261114_110408_5c556e.json), [workflow record](../../../runs/TASK-004/run_002_diffab_20261114_110408_5c556e/workflow.md), [input manifest](../../../runs/TASK-004/run_002_diffab_20261114_110408_5c556e/input_manifest.json), [run code (`graft_diffab.py`)](../../../runs/TASK-004/run_002_diffab_20261114_110408_5c556e/code/graft_diffab.py), [execution log (`agent_scientist_log.md`)](../../../runs/TASK-004/run_002_diffab_20261114_110408_5c556e/logs/agent_scientist_log.md). Limitations: All primary stage artifacts are present in the repository.

The workflow was DiffAb single-CDR codesign in context, deterministic sample ordering, grafting onto the evaluation scaffold, and the authors' evaluator.

Stage 1 ran DiffAb codesign_single.pt with the H_CDR3 target on the native-complex context to generate 32 unique H3 sequences (0 native copies, framework native). Stage 2 froze deterministic sample ordering before evaluation, with the first-ranked candidate 5bv7_diffab_g000. Stage 3 mapped the designed H3 blocks by sequence position onto the evaluation scaffold (grafting with IMGT-compatible insertion codes) and scored with the authors' evaluator (AAR, CAAR, in-place and Kabsch H3 RMSD, TMscore, lDDT, DockQ). Stage 4 wrote metrics.csv, candidates.csv, shortlist.csv, sequences.fasta, structures and the task comparison. The run_012 chat fixed three mid-run bugs: graft insertion-code column formatting, a model builder that dropped chains, and the evaluator's DockQ cwd dependency (caught by a native-vs-native control test at AAR 1.0 and TM 1.0, followed by a full rescore of all 64 candidates).

## 3. Workflow execution — Successful (`classification: 1`, `regression: 8.0/10`)

**Score justification:** Three bugs fixed; all 64 candidates rescored after DockQ fix

**Evidence & limitations:** Cited: [provenance record](provenance.json), [execution log (`agent_scientist_log.md`)](../../../runs/TASK-004/run_002_diffab_20261114_110408_5c556e/logs/agent_scientist_log.md), [execution log (`execution_summary.md`)](../../../runs/TASK-004/run_002_diffab_20261114_110408_5c556e/logs/execution_summary.md), [run code (`graft_diffab.py`)](../../../runs/TASK-004/run_002_diffab_20261114_110408_5c556e/code/graft_diffab.py), [result package report](REPORT.md). Limitations: All primary stage artifacts are present in the repository.

DiffAb produced 32 unique H3 sequences with 0 native copies and a native framework, scoring AAR 0.2747, H3 in-place RMSD 4.55 A, DockQ 0.5877.

The 32-sample means were AAR 0.2747 (SD 0.0693), CAAR 0.1458, in-place H3 RMSD 4.5504 A, Kabsch-aligned H3 RMSD 2.9005 A, TMscore 0.9785, lDDT 0.8956 and DockQ 0.5877; the frozen rank-1 candidate 5bv7_diffab_g000 scored AAR 0.2105, CAAR 0.0833, RMSD 4.8815/3.1348 A, TM 0.9779, lDDT 0.8984 and DockQ 0.6150. In-place H3 RMSD was far lower than run_001's 14.47 A because DiffAb saw the native pose, while sequence recovery was lower than AbFlow's 0.5263, consistent with the paper's own DiffAb finding. All 64 candidates across the two open-source tracks were rescored after the DockQ cwd fix.

## 4. Outcome — Accepted (`classification: 1`, `regression: 7.5/10`)

**Score justification:** Pose-conditioned results honestly below AbFlow sequence recovery

**Evidence & limitations:** Cited: [result package report](REPORT.md), [scientific report](scientific_report.md), [provenance record](provenance.json), [shortlist](shortlist.csv), [candidates table](candidates.csv), [metrics table](metrics.csv), [benchmark comparison (`agent_scientist_vs_reference.md`)](../../../benchmark/evaluation/TASK-004/comparisons/agent_scientist_vs_reference.md). Limitations: All primary stage artifacts are present in the repository.

The pose-conditioned DiffAb track reached AAR 0.2747 and DockQ 0.5877 (rank-1 0.6150), below AbFlow's sequence recovery and the published aggregate AAR 0.4234, with the pose-conditioned protocol declared as a difference.

The recorded means were AAR 0.2747, CAAR 0.1458, RMSD 4.5504 A in place and 2.9005 A aligned, TMscore 0.9785, lDDT 0.8956 and DockQ 0.5877; these sit below the published 60-case AAR (0.4234), CAAR (0.2824) and DockQ (0.423), and the higher TMscore reflects the native-complex conditioning rather than pose-blind reconstruction. Not established: comparability with run_001's pose-blind numbers (declared protocol difference), any benchmark aggregate reproduction from this single case, and DockQ v2.

## Supporting repository evidence

- [Task definition](../../../tasks/TASK-004-lcat-reference-fab-cdrh3-reconstruction/task.md)
- [Benchmark definition](../../../benchmark/definitions/TASK-004/reference.md)
- [Run configuration](../../../config/tasks/TASK-004/run_002_diffab_20261114_110408_5c556e.json)
- [Workflow record](../../../runs/TASK-004/run_002_diffab_20261114_110408_5c556e/workflow.md)
- [Input manifest](../../../runs/TASK-004/run_002_diffab_20261114_110408_5c556e/input_manifest.json)
- [Execution log (`agent_scientist_log.md`)](../../../runs/TASK-004/run_002_diffab_20261114_110408_5c556e/logs/agent_scientist_log.md)
- [Execution log (`execution_summary.md`)](../../../runs/TASK-004/run_002_diffab_20261114_110408_5c556e/logs/execution_summary.md)
- [Run code (`graft_diffab.py`)](../../../runs/TASK-004/run_002_diffab_20261114_110408_5c556e/code/graft_diffab.py)
- [Run code (`score_runs23_final.py`)](../../../runs/TASK-004/run_002_diffab_20261114_110408_5c556e/code/score_runs23_final.py)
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
