# Evaluation report — TASK-004 / run_011_abflow_diffab_20261110_130633_5de024

- **Task ID:** `TASK-004` (`task_004_lcat_reference_fab_cdrh3_reconstruction`)
- **Run ID:** `run_011_abflow_diffab_20261110_130633_5de024`
- **Machine-readable record:** [`evaluation.json`](evaluation.json)
- **Evaluation method:** `AI` (rubric-grounded AI scoring from archived repository evidence)
- **Evaluator:** `Nagajyothi12345`
- **Evaluation status:** `completed` — means all four stages were assessed from available repository evidence (no `null` stage scores), **even when the underlying scientific execution was `partial` or failed**. It does **not** imply that the underlying scientific run completed successfully.
- **Underlying run execution status:** `partial` (from [`provenance.json`](provenance.json); record kind: `native_chat_archive`)

## Score summary

| Stage | Classification | Label | Regression (0–10) | Score justification |
|---|---:|---|---:|---|
| `hypothesis_generation` | 1 | Valid | 8.0 | Rebuild-and-reproduce hypothesis with numeric published targets |
| `workflow_planning` | 1 | Correct | 8.0 | Gap audit then install-download-run plan; protocol discrepancy flagged |
| `workflow_execution` | 1 | Successful | 8.5 | 60/60 generated and scored, zero OOM; alignment artefact corrected |
| `outcome` | 1 | Accepted | 7.5 | Aggregates reproduced within rounding; mixed candidate results honest |

## Run context

**Record 10**  Earlier normal-agent benchmark chat · normal agent.
**Verified session**  `task4` · `20261110_130633_5de024`.
**Chat-to-result support**  Partial.

## 1. Hypothesis generation — Valid (`classification: 1`, `regression: 8.0/10`)

**Score justification:** Rebuild-and-reproduce hypothesis with numeric published targets

**Evidence & limitations:** Cited: [task definition](../../../tasks/TASK-004-lcat-reference-fab-cdrh3-reconstruction/task.md), [benchmark definition](../../../benchmark/definitions/TASK-004/reference.md), [workflow record](../../../runs/TASK-004/run_011_abflow_diffab_20261110_130633_5de024/workflow.md), [execution log (`agent_scientist_log.md`)](../../../runs/TASK-004/run_011_abflow_diffab_20261110_130633_5de024/logs/agent_scientist_log.md), [result package report](REPORT.md). Limitations: All primary stage artifacts are present in the repository.

The 5BV7 CDR-H3 reconstruction task was framed by how far it and the AbFlow 60-case benchmark could be reproduced with a local ProteinMPNN-plus-Boltz2 candidate set and the authors' evaluation stack.

The session (task4, 20261110_130633_5de024) worked task_004 with run 20261111_lcat_cdrh3_multworkflow, generating 20 ProteinMPNN H3 candidates, predicting 3 with Boltz2 and computing DockQ, and asking whether the published Table 1 and Table 2 aggregates (AAR 0.4234, CAAR 0.2824, TM 0.9736, lDDT 0.8522, DockQ 0.423/0.431, H3 RMSD 1.83) could be reproduced so the candidates could be compared fairly. The chat's hypothesis was that the AbFlow environment could be rebuilt locally to run structural lDDT and the full 60-case benchmark.

## 2. Workflow planning — Correct (`classification: 1`, `regression: 8.0/10`)

**Score justification:** Gap audit then install-download-run plan; protocol discrepancy flagged

**Evidence & limitations:** Cited: [run configuration](../../../config/tasks/TASK-004/run_011_abflow_diffab_20261110_130633_5de024.json), [workflow record](../../../runs/TASK-004/run_011_abflow_diffab_20261110_130633_5de024/workflow.md), [input manifest](../../../runs/TASK-004/run_011_abflow_diffab_20261110_130633_5de024/input_manifest.json), [run code (`inline_native_recipes/message_10017_call_4_recipe_0.py`)](../../../runs/TASK-004/run_011_abflow_diffab_20261110_130633_5de024/code/inline_native_recipes/message_10017_call_4_recipe_0.py), [execution log (`agent_scientist_log.md`)](../../../runs/TASK-004/run_011_abflow_diffab_20261110_130633_5de024/logs/agent_scientist_log.md). Limitations: All primary stage artifacts are present in the repository.

A two-part comparison was planned: compute structural lDDT and DockQ on the existing task-004 candidates against 5BV7, and run the original AbFlow test pipeline on all 60 RAbD cases to reproduce the aggregate baseline.

This session first audited the existing package (validation PASS on required files, candidate IDs, shortlist, CSV/JSON, structure links, DockQ evidence and checksums) and identified the gaps: structural lDDT uncomputable (no lddt executable, Python 3.14.7 versus the required 3.10.14, no AbFlow conda environment), the local AbFlow repository missing datasets/RAbD/test.json, test.pkl, test_surf.pkl and the 60-case inputs, and an RMSD/TM protocol discrepancy in the paper. It then planned to install the abflow_benchmark environment, download the authors' datasets.zip, regenerate the RAbD cache and run cal_metrics.py over all 60 cases before comparing the task candidates.

## 3. Workflow execution — Successful (`classification: 1`, `regression: 8.5/10`)

**Score justification:** 60/60 generated and scored, zero OOM; alignment artefact corrected

**Evidence & limitations:** Cited: [provenance record](provenance.json), [execution log (`agent_scientist_log.md`)](../../../runs/TASK-004/run_011_abflow_diffab_20261110_130633_5de024/logs/agent_scientist_log.md), [execution log (`execution_summary.md`)](../../../runs/TASK-004/run_011_abflow_diffab_20261110_130633_5de024/logs/execution_summary.md), [run code (`inline_native_recipes/message_10017_call_4_recipe_0.py`)](../../../runs/TASK-004/run_011_abflow_diffab_20261110_130633_5de024/code/inline_native_recipes/message_10017_call_4_recipe_0.py), [result package report](REPORT.md). Limitations: underlying run `execution_status` is `partial` in `provenance.json`.

The abflow_benchmark environment was built and the full 60-case AbFlow H3 benchmark on the RTX 3090 (60/60 generated, 60/60 metrics, 0 OOM) and reproduced the published aggregates, then scored the 3 task candidates against them.

## 4. Outcome — Accepted (`classification: 1`, `regression: 7.5/10`)

**Score justification:** Aggregates reproduced within rounding; mixed candidate results honest

**Evidence & limitations:** Cited: [result package report](REPORT.md), [provenance record](provenance.json), [benchmark comparison (`agent_scientist_vs_reference.md`)](../../../benchmark/evaluation/TASK-004/comparisons/agent_scientist_vs_reference.md). Limitations: no `scientific_report.md` retained in this run directory; no structured candidate/metric CSV tables (`shortlist.csv`, `candidates.csv`, `metrics.csv`) retained in this run directory.

The 60-case AbFlow aggregate was reproduced within rounding on every metric, while the 3 ProteinMPNN+Boltz2 candidates showed mixed results (higher AAR/CAAR/lDDT, lower TM, worse H3 RMSD and DockQ); the task stayed PARTIALLY BENCHMARKED.

Reproduced means were AAR 0.420873, CAAR 0.281865, TM 0.973615, lDDT 0.852355, DockQ 0.423950 and H3 RMSD 8.262940 A against published 0.4234, 0.2824, 0.9736, 0.8522, 0.423 and 8.25 A. The task candidates (20 generated, 3 predicted) had AAR 0.4737 and CAAR 0.5714 above the reproduced means but full-antibody TM 0.7759-0.8095 below 0.9736, Kabsch H3 RMSD 3.205-3.336 A versus 1.647 A and H3 DockQ 0.162-0.182 versus 0.4240, so no overall superiority over AbFlow was claimed. The first-pass TM of 0.0000 was a short-scope alignment artefact, not a benchmark value. Not established: DockQ v2, candidate-level lDDT on the AbFlow definition for more than 3 models, and any LCAT function.

## Supporting repository evidence

- [Task definition](../../../tasks/TASK-004-lcat-reference-fab-cdrh3-reconstruction/task.md)
- [Benchmark definition](../../../benchmark/definitions/TASK-004/reference.md)
- [Run configuration](../../../config/tasks/TASK-004/run_011_abflow_diffab_20261110_130633_5de024.json)
- [Workflow record](../../../runs/TASK-004/run_011_abflow_diffab_20261110_130633_5de024/workflow.md)
- [Input manifest](../../../runs/TASK-004/run_011_abflow_diffab_20261110_130633_5de024/input_manifest.json)
- [Execution log (`agent_scientist_log.md`)](../../../runs/TASK-004/run_011_abflow_diffab_20261110_130633_5de024/logs/agent_scientist_log.md)
- [Execution log (`execution_summary.md`)](../../../runs/TASK-004/run_011_abflow_diffab_20261110_130633_5de024/logs/execution_summary.md)
- [Run code (`inline_native_recipes/message_10017_call_4_recipe_0.py`)](../../../runs/TASK-004/run_011_abflow_diffab_20261110_130633_5de024/code/inline_native_recipes/message_10017_call_4_recipe_0.py)
- [Run code (`inline_native_recipes/message_10023_call_0_recipe_0.py`)](../../../runs/TASK-004/run_011_abflow_diffab_20261110_130633_5de024/code/inline_native_recipes/message_10023_call_0_recipe_0.py)
- [Run code (`inline_native_recipes/message_10072_call_0_recipe_0.py`)](../../../runs/TASK-004/run_011_abflow_diffab_20261110_130633_5de024/code/inline_native_recipes/message_10072_call_0_recipe_0.py)
- [Run code (`inline_native_recipes/message_10074_call_0_recipe_0.py`)](../../../runs/TASK-004/run_011_abflow_diffab_20261110_130633_5de024/code/inline_native_recipes/message_10074_call_0_recipe_0.py)
- [Run code (`inline_native_recipes/message_10151_call_0_recipe_0.py`)](../../../runs/TASK-004/run_011_abflow_diffab_20261110_130633_5de024/code/inline_native_recipes/message_10151_call_0_recipe_0.py)
- [Run code (`inline_native_recipes/message_10224_call_0_recipe_0.py`)](../../../runs/TASK-004/run_011_abflow_diffab_20261110_130633_5de024/code/inline_native_recipes/message_10224_call_0_recipe_0.py)
- [Result package report](REPORT.md)
- [Provenance record](provenance.json)
- [Task benchmark comparison (`agent_scientist_vs_reference.md`)](../../../benchmark/evaluation/TASK-004/comparisons/agent_scientist_vs_reference.md)
- [Task benchmark comparison (`agent_scientist_vs_specialist.md`)](../../../benchmark/evaluation/TASK-004/comparisons/agent_scientist_vs_specialist.md)
- [Task benchmark comparison (`specialist_vs_reference.md`)](../../../benchmark/evaluation/TASK-004/comparisons/specialist_vs_reference.md)
