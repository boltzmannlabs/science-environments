# Evaluation report — TASK-003 / run_001_rfantibody_20261114_110401_625a94

- **Task ID:** `TASK-003` (`task_003_pd1_framework_guided_cdr_design`)
- **Run ID:** `run_001_rfantibody_20261114_110401_625a94`
- **Machine-readable record:** [`evaluation.json`](evaluation.json)
- **Evaluation method:** `AI` (rubric-grounded AI scoring from archived repository evidence)
- **Evaluator:** `Nagajyothi12345`
- **Evaluation status:** `completed` — means all four stages were assessed from available repository evidence (no `null` stage scores), **even when the underlying scientific execution was `partial` or failed**. It does **not** imply that the underlying scientific run completed successfully.
- **Underlying run execution status:** `completed` (from [`provenance.json`](provenance.json); record kind: `scientific_execution_archive`)

## Score summary

| Stage | Classification | Label | Regression (0–10) | Score justification |
|---|---:|---|---:|---|
| `hypothesis_generation` | 1 | Valid | 8.5 | Gates named as decision criteria; H965 reference; deliverable specified |
| `workflow_planning` | 1 | Correct | 7.5 | Three-stage route matches hypothesis; explicit gates, no fallbacks |
| `workflow_execution` | 1 | Successful | 8.0 | Gate admitted zero as designed; artifacts retained, no job failure |
| `outcome` | 1 | Accepted | 7.0 | Honest zero evidenced; structural endpoints explicitly not established |

## Run context

**Record 1**  Completed eligibility screen · normal agent.
**Chat-to-result support**  Yes · record 7.

## 1. Hypothesis generation — Valid (`classification: 1`, `regression: 8.5/10`)

**Score justification:** Gates named as decision criteria; H965 reference; deliverable specified

**Evidence & limitations:** Cited: [task definition](../../../tasks/TASK-003-pd1-framework-guided-cdr-design/task.md), [benchmark definition](../../../benchmark/definitions/TASK-003/reference.md), [workflow record](../../../runs/TASK-003/run_001_rfantibody_20261114_110401_625a94/workflow.md), [execution log (`agent_scientist_log.md`)](../../../runs/TASK-003/run_001_rfantibody_20261114_110401_625a94/logs/agent_scientist_log.md), [scientific report](scientific_report.md). Limitations: All primary stage artifacts are present in the repository.

RF-Antibody scaffold redesign was expected to produce paired VH/VL candidates on the paper's fixed humanized framework.

The task is the PD-1 framework-guided CDR design from PMC12815924 (DOI 10.1038/s41467-025-67361-9): the fixed humanized framework IGHV3-23*01/IGKV1-5*01 with IGHJ4*02/IGKJ1*01 (Chothia CDR lengths H1 7, H2 6, H3 7-18, L1 11, L2 7, L3 9-11) with only the six CDRs editable, targeting the PD-1 ligand-binding surface (4ZQK chain B, Q15116 33-146; PD-L1 interface about residues 63-84 and 124-134) and the published H965 design (KD 81.6 nM) as reference. The hypothesis was that RF-Antibody (rfdiffusion_proteinmpnn) scaffold redesign would return paired designs that pass the framework-identity and CDR-length gates; the expected deliverable was a candidate inventory, shortlist and sequences file scored against the gate contract.

## 2. Workflow planning — Correct (`classification: 1`, `regression: 7.5/10`)

**Score justification:** Three-stage route matches hypothesis; explicit gates, no fallbacks

**Evidence & limitations:** Cited: [run configuration](../../../config/tasks/TASK-003/run_001_rfantibody_20261114_110401_625a94.json), [workflow record](../../../runs/TASK-003/run_001_rfantibody_20261114_110401_625a94/workflow.md), [input manifest](../../../runs/TASK-003/run_001_rfantibody_20261114_110401_625a94/input_manifest.json), [run code (`historical_shared/assemble_metrics.py`)](../../../runs/TASK-003/run_001_rfantibody_20261114_110401_625a94/code/historical_shared/assemble_metrics.py), [execution log (`agent_scientist_log.md`)](../../../runs/TASK-003/run_001_rfantibody_20261114_110401_625a94/logs/agent_scientist_log.md). Limitations: All primary stage artifacts are present in the repository.

The workflow was RF-Antibody generation followed by a sequence-identity, framework-preservation and CDR-length gate.

Stage 1 ran RF-Antibody (Boltzmann platform) to generate 40 paired candidate identities, returned as 80 heavy/light sequence records in the native generation tables. Stage 2 built the sequence-identity map linking the original tags to the 40 candidate identities. Stage 3 applied the framework and CDR-length gates required by the fixed-framework contract (FR byte-identity, CDR length windows, no new Cys, novelty) and wrote candidates.csv, shortlist.csv, sequences.fasta and metrics.csv with the gate results. The route was WF1 in the task's four-workflow plan; the later portfolio chat recorded that RF-Antibody made systematic H2 and junction edits that violated the framework contract, which this run's gate was designed to catch.

## 3. Workflow execution — Successful (`classification: 1`, `regression: 8.0/10`)

**Score justification:** Gate admitted zero as designed; artifacts retained, no job failure

**Evidence & limitations:** Cited: [provenance record](provenance.json), [execution log (`agent_scientist_log.md`)](../../../runs/TASK-003/run_001_rfantibody_20261114_110401_625a94/logs/agent_scientist_log.md), [execution log (`execution_summary.md`)](../../../runs/TASK-003/run_001_rfantibody_20261114_110401_625a94/logs/execution_summary.md), [run code (`historical_shared/assemble_metrics.py`)](../../../runs/TASK-003/run_001_rfantibody_20261114_110401_625a94/code/historical_shared/assemble_metrics.py), [result package report](REPORT.md). Limitations: All primary stage artifacts are present in the repository.

RF-Antibody returned 40 candidate identities (80 chain records) and the framework/CDR-length gate admitted zero.

The generation tables held 80 heavy/light sequence records for 40 candidate identities; the sequence-identity map linked each original tag to its candidate, and the framework and CDR-length assessment yielded 0 eligible candidates for the fixed-framework contract. The later audit attributed the zero to systematic H2 and junctional edits outside the allowed CDR windows (140 designed, 0 gate-passing across the route's attempts). No Boltz2 structural prediction was run because no candidate passed the gates, so shortlist.csv stayed empty; the generation library, identity map and gate results were retained as the route's delivered outputs. No platform job failure was recorded for the RF-Antibody job itself.

## 4. Outcome — Accepted (`classification: 1`, `regression: 7.0/10`)

**Score justification:** Honest zero evidenced; structural endpoints explicitly not established

**Evidence & limitations:** Cited: [result package report](REPORT.md), [scientific report](scientific_report.md), [provenance record](provenance.json), [shortlist](shortlist.csv), [candidates table](candidates.csv), [metrics table](metrics.csv), [benchmark comparison (`agent_scientist_vs_reference.md`)](../../../benchmark/evaluation/TASK-003/comparisons/agent_scientist_vs_reference.md). Limitations: All primary stage artifacts are present in the repository.

The route closed as an honest zero: 40 assessed, 0 eligible, with no structural score and no shortlist.

The recorded outcome was 40 candidate identities assessed, 80 heavy/light records and 0 eligible candidates, so RF-Antibody contributed a completed generation with a negative gate result to the task's four-workflow comparison. No ipTM, contact or property values exist for this route, and no candidate entered run_002's screening panel. The zero is specific to the fixed-framework contract (framework edits outside the CDR windows) and does not establish that RF-Antibody cannot design PD-1 binders under a looser scaffold contract. Not established: any structural confidence, epitope engagement or developability for RF-Antibody designs on this framework.

## Supporting repository evidence

- [Task definition](../../../tasks/TASK-003-pd1-framework-guided-cdr-design/task.md)
- [Benchmark definition](../../../benchmark/definitions/TASK-003/reference.md)
- [Run configuration](../../../config/tasks/TASK-003/run_001_rfantibody_20261114_110401_625a94.json)
- [Workflow record](../../../runs/TASK-003/run_001_rfantibody_20261114_110401_625a94/workflow.md)
- [Input manifest](../../../runs/TASK-003/run_001_rfantibody_20261114_110401_625a94/input_manifest.json)
- [Execution log (`agent_scientist_log.md`)](../../../runs/TASK-003/run_001_rfantibody_20261114_110401_625a94/logs/agent_scientist_log.md)
- [Execution log (`execution_summary.md`)](../../../runs/TASK-003/run_001_rfantibody_20261114_110401_625a94/logs/execution_summary.md)
- [Run code (`historical_shared/assemble_metrics.py`)](../../../runs/TASK-003/run_001_rfantibody_20261114_110401_625a94/code/historical_shared/assemble_metrics.py)
- [Run code (`historical_shared/assemble_run004.py`)](../../../runs/TASK-003/run_001_rfantibody_20261114_110401_625a94/code/historical_shared/assemble_run004.py)
- [Run code (`historical_shared/build_bundle.py`)](../../../runs/TASK-003/run_001_rfantibody_20261114_110401_625a94/code/historical_shared/build_bundle.py)
- [Run code (`historical_shared/build_complex.py`)](../../../runs/TASK-003/run_001_rfantibody_20261114_110401_625a94/code/historical_shared/build_complex.py)
- [Run code (`historical_shared/build_run004_comparison.py`)](../../../runs/TASK-003/run_001_rfantibody_20261114_110401_625a94/code/historical_shared/build_run004_comparison.py)
- [Run code (`historical_shared/build_spec_results.py`)](../../../runs/TASK-003/run_001_rfantibody_20261114_110401_625a94/code/historical_shared/build_spec_results.py)
- [Result package report](REPORT.md)
- [Scientific report](scientific_report.md)
- [Provenance record](provenance.json)
- [Shortlist](shortlist.csv)
- [Candidates table](candidates.csv)
- [Metrics table](metrics.csv)
- [Archived run metadata](run.json)
- [Task benchmark comparison (`agent_scientist_vs_reference.md`)](../../../benchmark/evaluation/TASK-003/comparisons/agent_scientist_vs_reference.md)
- [Task benchmark comparison (`agent_scientist_vs_specialist.md`)](../../../benchmark/evaluation/TASK-003/comparisons/agent_scientist_vs_specialist.md)
- [Task benchmark comparison (`specialist_vs_reference.md`)](../../../benchmark/evaluation/TASK-003/comparisons/specialist_vs_reference.md)
