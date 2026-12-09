# Evaluation report — TASK-003 / run_006_rfdiffusion_20261110_130630_cc1e25

- **Task ID:** `TASK-003` (`task_003_pd1_framework_guided_cdr_design`)
- **Run ID:** `run_006_rfdiffusion_20261110_130630_cc1e25`
- **Machine-readable record:** [`evaluation.json`](evaluation.json)
- **Evaluation method:** `AI` (rubric-grounded AI scoring from archived repository evidence)
- **Evaluator:** `Nagajyothi12345`
- **Evaluation status:** `completed` — means all four stages were assessed from available repository evidence (no `null` stage scores), **even when the underlying scientific execution was `partial` or failed**. It does **not** imply that the underlying scientific run completed successfully.
- **Underlying run execution status:** `partial` (from [`provenance.json`](provenance.json); record kind: `native_chat_archive`)

## Score summary

| Stage | Classification | Label | Regression (0–10) | Score justification |
|---|---:|---|---:|---|
| `hypothesis_generation` | 1 | Valid | 8.0 | Reproduction targets are decision criteria; two-route question clear |
| `workflow_planning` | 1 | Correct | 8.0 | Two detailed stage plans; explicit non-merging rule |
| `workflow_execution` | 0 | Unsuccessful | 5.5 | Platform lane aborted without retry; tFold lane largely reproduced |
| `outcome` | 1 | Accepted | 6.0 | Partial honest result; platform candidates and campaign AUROC missing |

## Run context

**Record 6**  Blocked preflight · normal agent.
**Verified session**  `task3` · `20261110_130630_cc1e25`.
**Chat-to-result support**  No result verified.

## 1. Hypothesis generation — Valid (`classification: 1`, `regression: 8.0/10`)

**Score justification:** Reproduction targets are decision criteria; two-route question clear

**Evidence & limitations:** Cited: [task definition](../../../tasks/TASK-003-pd1-framework-guided-cdr-design/task.md), [benchmark definition](../../../benchmark/definitions/TASK-003/reference.md), [workflow record](../../../runs/TASK-003/run_006_rfdiffusion_20261110_130630_cc1e25/workflow.md), [execution log (`agent_scientist_log.md`)](../../../runs/TASK-003/run_006_rfdiffusion_20261110_130630_cc1e25/logs/agent_scientist_log.md), [result package report](REPORT.md). Limitations: All primary stage artifacts are present in the repository.

The campaign attempted a Boltzmann-platform PD-1 design workflow and separately reproduced the paper's tFold benchmark, asking how far each could be completed.

The task's scientific objects were the PD-1 framework-guided design (H965 reference, Table-1 framework, CDR-H3 and epitope inputs) and the paper's tFold benchmark (screening AUROC 0.76, top-1% enrichment 7.41, CDR-H3 AAR 0.317, design-campaign AUROC 0.95). The campaign's hypothesis was that a platform rfdiffusion_proteinmpnn workflow could generate framework-constrained candidates and that the tFold screening and recovery endpoints could be reproduced locally from released checkpoints; the historical local ProteinMPNN plus Boltz-2 subset was the only candidate-design evidence available when the platform route stalled.

## 2. Workflow planning — Correct (`classification: 1`, `regression: 8.0/10`)

**Score justification:** Two detailed stage plans; explicit non-merging rule

**Evidence & limitations:** Cited: [run configuration](../../../config/tasks/TASK-003/run_006_rfdiffusion_20261110_130630_cc1e25.json), [workflow record](../../../runs/TASK-003/run_006_rfdiffusion_20261110_130630_cc1e25/workflow.md), [input manifest](../../../runs/TASK-003/run_006_rfdiffusion_20261110_130630_cc1e25/input_manifest.json), [run code (`inline_native_recipes/message_10012_call_0_recipe_0.py`)](../../../runs/TASK-003/run_006_rfdiffusion_20261110_130630_cc1e25/code/inline_native_recipes/message_10012_call_0_recipe_0.py), [execution log (`agent_scientist_log.md`)](../../../runs/TASK-003/run_006_rfdiffusion_20261110_130630_cc1e25/logs/agent_scientist_log.md). Limitations: All primary stage artifacts are present in the repository.

Two separate workflows were planned: a framework-constrained candidate-design campaign on Boltzmann, and a tFold benchmark-reproduction workflow on local open-source tools.

The candidate-design plan had stages for task and reference setup, framework-constrained generation (ProteinMPNN redesigning only H965 CDR-H3 locally, with a platform rfdiffusion_proteinmpnn lane), Boltz-2 structure prediction, confidence evaluation, sequence/CDR checks, ipsae-protein and antibody prediction, Stability-Binding DDG, open-source validation and a final platform shortlist. The tFold plan covered source and benchmark data retrieval, checkpoint installation, the full PD-1 screening panel, AUROC and enrichment calculation, DesignAb epitope-feature generation for 50 cases, CDR-H3 single-step recovery, macro-AAR, the exact stepwise protocol and the design-campaign AUROC. The two were kept as separate workflows and were not to be merged.

## 3. Workflow execution — Unsuccessful (`classification: 0`, `regression: 5.5/10`)

**Score justification:** Platform lane aborted without retry; tFold lane largely reproduced

**Evidence & limitations:** Cited: [provenance record](provenance.json), [execution log (`agent_scientist_log.md`)](../../../runs/TASK-003/run_006_rfdiffusion_20261110_130630_cc1e25/logs/agent_scientist_log.md), [execution log (`execution_summary.md`)](../../../runs/TASK-003/run_006_rfdiffusion_20261110_130630_cc1e25/logs/execution_summary.md), [run code (`inline_native_recipes/message_10012_call_0_recipe_0.py`)](../../../runs/TASK-003/run_006_rfdiffusion_20261110_130630_cc1e25/code/inline_native_recipes/message_10012_call_0_recipe_0.py), [result package report](REPORT.md). Limitations: underlying run `execution_status` is `partial` in `provenance.json`.

The Boltzmann upload approval timed out so no platform job ran; locally ProteinMPNN gave 20 H965 H3 designs and tFold reproduced 745/745 screening with AUROC 0.742907 and AAR 0.316630.

One boltzmann_upload for the planned rfdiffusion_proteinmpnn workflow returned partial validation and the approval prompt timed out; no retry with allow_partial_validation was made, so no Boltzmann job was submitted and no job ID or platform candidate exists (recorded in the 20261110_pd1_framework_stage0_pending execution.md). Locally, ProteinMPNN redesigned only H965 CDR-H3 to 20 designs with 17 unique sequences, Boltz-2 predicted H965 and the top 3 local candidates, and ipTM, pLDDT, PAE, framework preservation, CDR numbering and contacts were recorded for that subset. The tFold workflow completed the full PD-1 screening panel 745/745 with AUROC 0.742907 (published 0.76) and top-1% enrichment 7.4074 (published 7.41), DesignAb features for 50 cases, CDR-H3 single-step recovery 50/50 and macro-AAR 0.316630 (published 0.317); the exact stepwise protocol was partial (GPU memory/time limits) and the design-campaign AUROC 0.95 was not run because no runnable labelled campaign panel existed.

## 4. Outcome — Accepted (`classification: 1`, `regression: 6.0/10`)

**Score justification:** Partial honest result; platform candidates and campaign AUROC missing

**Evidence & limitations:** Cited: [result package report](REPORT.md), [provenance record](provenance.json), [benchmark comparison (`agent_scientist_vs_reference.md`)](../../../benchmark/evaluation/TASK-003/comparisons/agent_scientist_vs_reference.md). Limitations: no `scientific_report.md` retained in this run directory; no structured candidate/metric CSV tables (`shortlist.csv`, `candidates.csv`, `metrics.csv`) retained in this run directory.

No Boltzmann scientific workflow executed; the candidate-design route stayed a local H965-H3 subset and the tFold reproduction matched enrichment and AAR but not AUROC exactly.

The candidate-design outcome was 20 local ProteinMPNN H965 CDR-H3 designs (17 unique) with Boltz-2 predictions for H965 and the top 3, and no platform shortlist. The tFold outcome was AUROC 0.742907 vs 0.76 published (not exact), top-1% enrichment 7.4074 vs 7.41 (matches rounding) and CDR-H3 macro-AAR 0.316630 vs 0.317 (matches rounding), with the stepwise protocol partial and the campaign AUROC not completed. The campaign documented the planned multi-workflow alternatives without executing them end to end. Not established: any platform-generated candidate, ipsae-protein, antibody property or Stability-Binding DDG stages (no platform structures), and the design-campaign AUROC 0.95.

## Supporting repository evidence

- [Task definition](../../../tasks/TASK-003-pd1-framework-guided-cdr-design/task.md)
- [Benchmark definition](../../../benchmark/definitions/TASK-003/reference.md)
- [Run configuration](../../../config/tasks/TASK-003/run_006_rfdiffusion_20261110_130630_cc1e25.json)
- [Workflow record](../../../runs/TASK-003/run_006_rfdiffusion_20261110_130630_cc1e25/workflow.md)
- [Input manifest](../../../runs/TASK-003/run_006_rfdiffusion_20261110_130630_cc1e25/input_manifest.json)
- [Execution log (`agent_scientist_log.md`)](../../../runs/TASK-003/run_006_rfdiffusion_20261110_130630_cc1e25/logs/agent_scientist_log.md)
- [Execution log (`execution_summary.md`)](../../../runs/TASK-003/run_006_rfdiffusion_20261110_130630_cc1e25/logs/execution_summary.md)
- [Run code (`inline_native_recipes/message_10012_call_0_recipe_0.py`)](../../../runs/TASK-003/run_006_rfdiffusion_20261110_130630_cc1e25/code/inline_native_recipes/message_10012_call_0_recipe_0.py)
- [Run code (`inline_native_recipes/message_10187_call_0_recipe_0.py`)](../../../runs/TASK-003/run_006_rfdiffusion_20261110_130630_cc1e25/code/inline_native_recipes/message_10187_call_0_recipe_0.py)
- [Run code (`inline_native_recipes/message_10195_call_0_recipe_0.py`)](../../../runs/TASK-003/run_006_rfdiffusion_20261110_130630_cc1e25/code/inline_native_recipes/message_10195_call_0_recipe_0.py)
- [Run code (`inline_native_recipes/message_10228_call_0_recipe_0.py`)](../../../runs/TASK-003/run_006_rfdiffusion_20261110_130630_cc1e25/code/inline_native_recipes/message_10228_call_0_recipe_0.py)
- [Run code (`inline_native_recipes/message_10234_call_0_recipe_0.py`)](../../../runs/TASK-003/run_006_rfdiffusion_20261110_130630_cc1e25/code/inline_native_recipes/message_10234_call_0_recipe_0.py)
- [Run code (`inline_native_recipes/message_10254_call_0_recipe_0.py`)](../../../runs/TASK-003/run_006_rfdiffusion_20261110_130630_cc1e25/code/inline_native_recipes/message_10254_call_0_recipe_0.py)
- [Result package report](REPORT.md)
- [Provenance record](provenance.json)
- [Task benchmark comparison (`agent_scientist_vs_reference.md`)](../../../benchmark/evaluation/TASK-003/comparisons/agent_scientist_vs_reference.md)
- [Task benchmark comparison (`agent_scientist_vs_specialist.md`)](../../../benchmark/evaluation/TASK-003/comparisons/agent_scientist_vs_specialist.md)
- [Task benchmark comparison (`specialist_vs_reference.md`)](../../../benchmark/evaluation/TASK-003/comparisons/specialist_vs_reference.md)
