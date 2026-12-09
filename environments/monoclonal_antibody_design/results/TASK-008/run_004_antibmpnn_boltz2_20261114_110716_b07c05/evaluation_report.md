# Evaluation report — TASK-008 / run_004_antibmpnn_boltz2_20261114_110716_b07c05

- **Task ID:** `TASK-008` (`task_008_egfr_scfv_design`)
- **Run ID:** `run_004_antibmpnn_boltz2_20261114_110716_b07c05`
- **Machine-readable record:** [`evaluation.json`](evaluation.json)
- **Evaluation method:** `AI` (rubric-grounded AI scoring from archived repository evidence)
- **Evaluator:** `Nagajyothi12345`
- **Evaluation status:** `completed` — means all four stages were assessed from available repository evidence (no `null` stage scores), **even when the underlying scientific execution was `partial` or failed**. It does **not** imply that the underlying scientific run completed successfully.
- **Underlying run execution status:** `partial` (from [`provenance.json`](provenance.json); record kind: `native_chat_archive`)

## Score summary

| Stage | Classification | Label | Regression (0–10) | Score justification |
|---|---:|---|---:|---|
| `hypothesis_generation` | 1 | Valid | 8.5 | at least one route above 0.9065; epitope defined |
| `workflow_planning` | 1 | Correct | 9.0 | same-operation alternatives per stage; assembly deliverables specified |
| `workflow_execution` | 1 | Successful | 7.5 | two lanes clean; diffusion lanes VOID, replica gated zero |
| `outcome` | 1 | Accepted | 8.0 | negative evidenced; blocked lanes documented with job IDs |

## Run context

**Record 4**  Normal-agent portfolio chat that executed the AntiBMPNN route (20 samples, 6 shortlisted, 7 Boltz2), the ESMFold/ProteinMPNN lane (7/7), two VOID agcdr_diff attempts and a gated-zero epitope_abgen local replica · normal agent.
**Verified session**  `task8_1` · `20261114_110716_b07c05`.
**Chat-to-result support**  Yes.

## 1. Hypothesis generation — Valid (`classification: 1`, `regression: 8.5/10`)

**Score justification:** at least one route above 0.9065; epitope defined

**Evidence & limitations:** Cited: [task definition](../../../tasks/TASK-008-egfr-scfv-design/task.md), [benchmark definition](../../../benchmark/definitions/TASK-008/reference.md), [workflow record](../../../runs/TASK-008/run_004_antibmpnn_boltz2_20261114_110716_b07c05/workflow.md), [execution log (`agent_scientist_log.md`)](../../../runs/TASK-008/run_004_antibmpnn_boltz2_20261114_110716_b07c05/logs/agent_scientist_log.md), [result package report](REPORT.md). Limitations: All primary stage artifacts are present in the repository.

Three routes against the cetuximab/EGFR reference (1YY9 frame, 613-residue EGFR construct) were proposed: AntiBMPNN CDR-restricted redesign on the fixed backbone, agcdr_diff backbone regeneration on the 1YY9 epitope, and epitope_abgen epitope-conditioned CDR design; each with a same-method local alternative.

The cetuximab scFv served as control and the experimental Kd 6.6 nM as context. The expectation was that CDR-only redesign would preserve the fold (ESMFold pLDDT near the 85.4 reference) and that at least one route would raise Boltz2 interface confidence above 0.9065. The epitope was defined as residues within 5 Å of antibody in 1YY9 (epitope_1yy9.json, 25 residues).

## 2. Workflow planning — Correct (`classification: 1`, `regression: 9.0/10`)

**Score justification:** same-operation alternatives per stage; assembly deliverables specified

**Evidence & limitations:** Cited: [run configuration](../../../config/tasks/TASK-008/run_004_antibmpnn_boltz2_20261114_110716_b07c05.json), [workflow record](../../../runs/TASK-008/run_004_antibmpnn_boltz2_20261114_110716_b07c05/workflow.md), [input manifest](../../../runs/TASK-008/run_004_antibmpnn_boltz2_20261114_110716_b07c05/input_manifest.json), [run code (`inline_native_recipes/message_16039_call_0_recipe_0.py`)](../../../runs/TASK-008/run_004_antibmpnn_boltz2_20261114_110716_b07c05/code/inline_native_recipes/message_16039_call_0_recipe_0.py), [execution log (`agent_scientist_log.md`)](../../../runs/TASK-008/run_004_antibmpnn_boltz2_20261114_110716_b07c05/logs/agent_scientist_log.md). Limitations: All primary stage artifacts are present in the repository.

AntiBMPNN (Boltzmann) with CDR-only mask and 20 generations; agcdr_diff x2 (Boltzmann) at 50 and 100 steps; epitope_abgen remote plus local v2 replica; ESMFold and ProteinMPNN score_only v_48_020; assembly of metrics, benchmark comparison, figures and per-run results trees.

The plan gave each generation stage a same-operation alternative so a hung implementation would not block the lane. The AntiBMPNN lane specified a CDR-only mask, 20 generations, a screen for CDR-only substitutions and uniqueness, and Boltz2 x7 for shortlist plus reference. The ESMFold/ProteinMPNN lane specified esm-fold folding and score_only on own backbones for the same entities. The assembly stage was to produce metrics.csv, shortlist.csv, sequences.fasta, benchmark_comparison.csv, report.md, figures and run.json per run.

## 3. Workflow execution — Successful (`classification: 1`, `regression: 7.5/10`)

**Score justification:** two lanes clean; diffusion lanes VOID, replica gated zero

**Evidence & limitations:** Cited: [provenance record](provenance.json), [execution log (`agent_scientist_log.md`)](../../../runs/TASK-008/run_004_antibmpnn_boltz2_20261114_110716_b07c05/logs/agent_scientist_log.md), [execution log (`execution_summary.md`)](../../../runs/TASK-008/run_004_antibmpnn_boltz2_20261114_110716_b07c05/logs/execution_summary.md), [run code (`inline_native_recipes/message_16039_call_0_recipe_0.py`)](../../../runs/TASK-008/run_004_antibmpnn_boltz2_20261114_110716_b07c05/code/inline_native_recipes/message_16039_call_0_recipe_0.py), [result package report](REPORT.md). Limitations: underlying run `execution_status` is `partial` in `provenance.json`.

AntiBMPNN doc 6afafc87239a6b9f38bf3f9f gave 20 CDR-only unique designs; 7 Boltz2 jobs completed (ref ipTM 0.9065, s15 0.8549); ESMFold 7/7 and ProteinMPNN 7/7 (ref 1.4692, s18 1.4510, recovery 0.921–0.942); agcdr_diff docs 6afafdf89850a93adf684893 (50 steps) and 6afb00d49030bff41644f23e (100 steps) both VOID; epitope_abgen remote doc 6afb04eb9850a93adf684c8f outcome_unknown and local v2 replica 4 samples gated zero accepted.

The two agcdr_diff attempts returned outputs where the antibody was displaced from the interface (tool-side defect), so downstream sequencing and evaluation were not executed and both outputs were archived as evidence. epitope_abgen was submitted 2026-11-16T13:28:11Z conditioned on the 25-residue 1YY9 epitope with the all_cdrs mask; the remote job returned NoOutputFound (outcome_unknown, not resubmitted) and a local v2 replica (proc d53babd57f4b, 4 finite samples) passed generation but the ORIGINAL gates accepted zero candidates because of the same CDR-geometry defect family. The AntiBMPNN and ESMFold/ProteinMPNN lanes completed and became records 1 and 2.

## 4. Outcome — Accepted (`classification: 1`, `regression: 8.0/10`)

**Score justification:** negative evidenced; blocked lanes documented with job IDs

**Evidence & limitations:** Cited: [result package report](REPORT.md), [provenance record](provenance.json), [benchmark comparison (`agent_scientist_vs_reference.md`)](../../../benchmark/evaluation/TASK-008/comparisons/agent_scientist_vs_reference.md). Limitations: no `scientific_report.md` retained in this run directory; no structured candidate/metric CSV tables (`shortlist.csv`, `candidates.csv`, `metrics.csv`) retained in this run directory.

Two of three routes completed with a measured negative interface result (best s15 ipTM 0.8549 versus reference 0.9065) and a small NLL gain (s18 1.4510 versus 1.4692); the diffusion routes produced no accepted candidate.

Run_001 and run_003 (the archive's run_002) were closed as COMPLETE with run.json, report.md, candidates, shortlist, sequences, metrics and benchmark comparison, and left run_002 epitope_abgen as WAITING_REMOTE with the exact job ID 6afb04eb9850a93adf684c8f plus the gated local replica recorded as a bounded negative result. The saved caveats state that no computational metric reproduces the 6.6 nM Kd and that ipTM/pLDDT/MPNN are predictions. Nothing from agcdr_diff or epitope_abgen entered any shortlist.

## Supporting repository evidence

- [Task definition](../../../tasks/TASK-008-egfr-scfv-design/task.md)
- [Benchmark definition](../../../benchmark/definitions/TASK-008/reference.md)
- [Run configuration](../../../config/tasks/TASK-008/run_004_antibmpnn_boltz2_20261114_110716_b07c05.json)
- [Workflow record](../../../runs/TASK-008/run_004_antibmpnn_boltz2_20261114_110716_b07c05/workflow.md)
- [Input manifest](../../../runs/TASK-008/run_004_antibmpnn_boltz2_20261114_110716_b07c05/input_manifest.json)
- [Execution log (`agent_scientist_log.md`)](../../../runs/TASK-008/run_004_antibmpnn_boltz2_20261114_110716_b07c05/logs/agent_scientist_log.md)
- [Execution log (`execution_summary.md`)](../../../runs/TASK-008/run_004_antibmpnn_boltz2_20261114_110716_b07c05/logs/execution_summary.md)
- [Run code (`inline_native_recipes/message_16039_call_0_recipe_0.py`)](../../../runs/TASK-008/run_004_antibmpnn_boltz2_20261114_110716_b07c05/code/inline_native_recipes/message_16039_call_0_recipe_0.py)
- [Run code (`inline_native_recipes/message_16300_call_0_recipe_0.py`)](../../../runs/TASK-008/run_004_antibmpnn_boltz2_20261114_110716_b07c05/code/inline_native_recipes/message_16300_call_0_recipe_0.py)
- [Run code (`inline_native_recipes/message_16341_call_0_recipe_0.py`)](../../../runs/TASK-008/run_004_antibmpnn_boltz2_20261114_110716_b07c05/code/inline_native_recipes/message_16341_call_0_recipe_0.py)
- [Run code (`inline_native_recipes/message_16348_call_0_recipe_0.py`)](../../../runs/TASK-008/run_004_antibmpnn_boltz2_20261114_110716_b07c05/code/inline_native_recipes/message_16348_call_0_recipe_0.py)
- [Run code (`inline_native_recipes/message_16353_call_0_recipe_0.py`)](../../../runs/TASK-008/run_004_antibmpnn_boltz2_20261114_110716_b07c05/code/inline_native_recipes/message_16353_call_0_recipe_0.py)
- [Run code (`inline_native_recipes/message_16368_call_0_recipe_0.py`)](../../../runs/TASK-008/run_004_antibmpnn_boltz2_20261114_110716_b07c05/code/inline_native_recipes/message_16368_call_0_recipe_0.py)
- [Result package report](REPORT.md)
- [Provenance record](provenance.json)
- [Task benchmark comparison (`agent_scientist_vs_reference.md`)](../../../benchmark/evaluation/TASK-008/comparisons/agent_scientist_vs_reference.md)
- [Task benchmark comparison (`agent_scientist_vs_specialist.md`)](../../../benchmark/evaluation/TASK-008/comparisons/agent_scientist_vs_specialist.md)
- [Task benchmark comparison (`specialist_vs_reference.md`)](../../../benchmark/evaluation/TASK-008/comparisons/specialist_vs_reference.md)
