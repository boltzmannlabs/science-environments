# Evaluation report — TASK-009 / run_006_antibmpnn_epitope_abgen_20261114_110828_d1f80d

- **Task ID:** `TASK-009` (`task_009_trem2_scfv_design`)
- **Run ID:** `run_006_antibmpnn_epitope_abgen_20261114_110828_d1f80d`
- **Machine-readable record:** [`evaluation.json`](evaluation.json)
- **Evaluation method:** `AI` (rubric-grounded AI scoring from archived repository evidence)
- **Evaluator:** `Nagajyothi12345`
- **Evaluation status:** `completed` — means all four stages were assessed from available repository evidence (no `null` stage scores), **even when the underlying scientific execution was `partial` or failed**. It does **not** imply that the underlying scientific run completed successfully.
- **Underlying run execution status:** `partial` (from [`provenance.json`](provenance.json); record kind: `native_chat_archive`)

## Score summary

| Stage | Classification | Label | Regression (0–10) | Score justification |
|---|---:|---|---:|---|
| `hypothesis_generation` | 1 | Valid | 8.5 | at least one of four routes would exceed 0.8987 |
| `workflow_planning` | 1 | Correct | 8.0 | per-route inputs and echo_exact_match verification specified |
| `workflow_execution` | 1 | Successful | 7.0 | remote follow-up marked the partial closeout item |
| `outcome` | 1 | Accepted | 7.0 | one lane item open; per-route bests recorded |

## Run context

**Record 6**  Normal-agent portfolio chat that ran the AntiBMPNN, IgDesign, AgCDR and epitope_abgen routes for TREM2 and a remote follow-up, producing the four accepted route packages · normal agent.
**Verified session**  `task9_1` · `20261114_110828_d1f80d`.
**Chat-to-result support**  Partial.

## 1. Hypothesis generation — Valid (`classification: 1`, `regression: 8.5/10`)

**Score justification:** at least one of four routes would exceed 0.8987

**Evidence & limitations:** Cited: [task definition](../../../tasks/TASK-009-trem2-scfv-design/task.md), [benchmark definition](../../../benchmark/definitions/TASK-009/reference.md), [workflow record](../../../runs/TASK-009/run_006_antibmpnn_epitope_abgen_20261114_110828_d1f80d/workflow.md), [execution log (`agent_scientist_log.md`)](../../../runs/TASK-009/run_006_antibmpnn_epitope_abgen_20261114_110828_d1f80d/logs/agent_scientist_log.md), [result package report](REPORT.md). Limitations: All primary stage artifacts are present in the repository.

Four distinct generators (AntiBMPNN fixed-backbone, IgDesign language-model heavy-CDR design, AgCDR backbone diversification, epitope_abgen epitope-conditioned backbone) would be compared against the same TREM2 reference control to find which produced the highest matched Boltz2 ipTM.

The reference scFv–TREM2 complex served as control; the expectation was that at least one of the four routes would exceed 0.8987 ipTM. Each route carried its own sub-hypothesis: fixed-backbone sampling tests sequence-only changes, IgDesign tests paired-context language-model sampling, AgCDR tests loop conformational change, and epitope_abgen tests epitope-aware backbone placement.

## 2. Workflow planning — Correct (`classification: 1`, `regression: 8.0/10`)

**Score justification:** per-route inputs and echo_exact_match verification specified

**Evidence & limitations:** Cited: [run configuration](../../../config/tasks/TASK-009/run_006_antibmpnn_epitope_abgen_20261114_110828_d1f80d.json), [workflow record](../../../runs/TASK-009/run_006_antibmpnn_epitope_abgen_20261114_110828_d1f80d/workflow.md), [input manifest](../../../runs/TASK-009/run_006_antibmpnn_epitope_abgen_20261114_110828_d1f80d/input_manifest.json), [run code (`inline_native_recipes/message_16133_call_0_recipe_0.py`)](../../../runs/TASK-009/run_006_antibmpnn_epitope_abgen_20261114_110828_d1f80d/code/inline_native_recipes/message_16133_call_0_recipe_0.py), [execution log (`agent_scientist_log.md`)](../../../runs/TASK-009/run_006_antibmpnn_epitope_abgen_20261114_110828_d1f80d/logs/agent_scientist_log.md). Limitations: All primary stage artifacts are present in the repository.

Route 1 AntiBMPNN 40 samples with chain-local CDR masks; route 2 IgDesign 100 samples with heavy-CDR mask; route 3 AgCDR 8 samples then AntiBMPNN 40 on sample 7; route 4 epitope_abgen 4 samples (seed 2026) then AntiBMPNN 40 per backbone; Boltz2 matched evaluation with exact sequence verification for every route; remote follow-up for the epitope_abgen lane.

The plan gave each route its own inputs directory (cdr_mask.json, imgt_numbering.json, hcdr123_trem2.yaml, prepared epitope and feature tensors) and a Boltz2 evaluation with echo_exact_match verification. The remote follow-up concerned the epitope_abgen lane's platform job. The benchmark comparison was to use the published catalog values as context and the matched execution control for deltas.

## 3. Workflow execution — Successful (`classification: 1`, `regression: 7.0/10`)

**Score justification:** remote follow-up marked the partial closeout item

**Evidence & limitations:** Cited: [provenance record](provenance.json), [execution log (`agent_scientist_log.md`)](../../../runs/TASK-009/run_006_antibmpnn_epitope_abgen_20261114_110828_d1f80d/logs/agent_scientist_log.md), [execution log (`execution_summary.md`)](../../../runs/TASK-009/run_006_antibmpnn_epitope_abgen_20261114_110828_d1f80d/logs/execution_summary.md), [run code (`inline_native_recipes/message_16133_call_0_recipe_0.py`)](../../../runs/TASK-009/run_006_antibmpnn_epitope_abgen_20261114_110828_d1f80d/code/inline_native_recipes/message_16133_call_0_recipe_0.py), [result package report](REPORT.md). Limitations: underlying run `execution_status` is `partial` in `provenance.json`.

The four routes produced 40/100/40/160 raw candidates, 39/95/40/94 passing, and 4/4/4/3 accepted Boltz2 predictions; best ipTM per route was 0.7969 (cand10), 0.8618 (cand067), 0.7413 (cand032) and 0.6039 (s2_cand13) against the 0.8987 control; the remote follow-up was recorded.

Route 1 AntiBMPNN gave 40 candidates, 39 unique, 4 evaluated (0.3062–0.7969). Route 2 IgDesign gave 100 rows, 95 passing unique, 4 evaluated on the v3 echo-verified panel (0.7326–0.8618). Route 3 AgCDR gave 8 backbones, 40 sequences on sample 7, 4 evaluated (0.3633–0.7413). Route 4 epitope_abgen gave 4 backbones, 160 sequences, 94 passing with sample 0 eliminated by the cysteine gate, 3 verified predictions (0.3125–0.6039). The chat's closeout marks the remote follow-up as the partial item, which is why chat-to-result support is Partial.

## 4. Outcome — Accepted (`classification: 1`, `regression: 7.0/10`)

**Score justification:** one lane item open; per-route bests recorded

**Evidence & limitations:** Cited: [result package report](REPORT.md), [provenance record](provenance.json), [benchmark comparison (`agent_scientist_vs_reference.md`)](../../../benchmark/evaluation/TASK-009/comparisons/agent_scientist_vs_reference.md). Limitations: no `scientific_report.md` retained in this run directory; no structured candidate/metric CSV tables (`shortlist.csv`, `candidates.csv`, `metrics.csv`) retained in this run directory.

The best result across all routes was cand067 at ipTM 0.8618 (delta -0.0369 versus 0.8987); no route beat the control, and the four route packages became records 1–4.

Per-route best values and the control reproduction were recorded (0.8987 versus published 0.90096). The remote follow-up left one lane item open. Affinity was not measured. Record 5 later aggregated these packages under one matched protocol.

## Supporting repository evidence

- [Task definition](../../../tasks/TASK-009-trem2-scfv-design/task.md)
- [Benchmark definition](../../../benchmark/definitions/TASK-009/reference.md)
- [Run configuration](../../../config/tasks/TASK-009/run_006_antibmpnn_epitope_abgen_20261114_110828_d1f80d.json)
- [Workflow record](../../../runs/TASK-009/run_006_antibmpnn_epitope_abgen_20261114_110828_d1f80d/workflow.md)
- [Input manifest](../../../runs/TASK-009/run_006_antibmpnn_epitope_abgen_20261114_110828_d1f80d/input_manifest.json)
- [Execution log (`agent_scientist_log.md`)](../../../runs/TASK-009/run_006_antibmpnn_epitope_abgen_20261114_110828_d1f80d/logs/agent_scientist_log.md)
- [Execution log (`execution_summary.md`)](../../../runs/TASK-009/run_006_antibmpnn_epitope_abgen_20261114_110828_d1f80d/logs/execution_summary.md)
- [Run code (`inline_native_recipes/message_16133_call_0_recipe_0.py`)](../../../runs/TASK-009/run_006_antibmpnn_epitope_abgen_20261114_110828_d1f80d/code/inline_native_recipes/message_16133_call_0_recipe_0.py)
- [Run code (`inline_native_recipes/message_16141_call_0_recipe_0.py`)](../../../runs/TASK-009/run_006_antibmpnn_epitope_abgen_20261114_110828_d1f80d/code/inline_native_recipes/message_16141_call_0_recipe_0.py)
- [Run code (`inline_native_recipes/message_16148_call_0_recipe_0.py`)](../../../runs/TASK-009/run_006_antibmpnn_epitope_abgen_20261114_110828_d1f80d/code/inline_native_recipes/message_16148_call_0_recipe_0.py)
- [Run code (`inline_native_recipes/message_16181_call_0_recipe_0.py`)](../../../runs/TASK-009/run_006_antibmpnn_epitope_abgen_20261114_110828_d1f80d/code/inline_native_recipes/message_16181_call_0_recipe_0.py)
- [Run code (`inline_native_recipes/message_16188_call_0_recipe_0.py`)](../../../runs/TASK-009/run_006_antibmpnn_epitope_abgen_20261114_110828_d1f80d/code/inline_native_recipes/message_16188_call_0_recipe_0.py)
- [Run code (`inline_native_recipes/message_16190_call_0_recipe_0.py`)](../../../runs/TASK-009/run_006_antibmpnn_epitope_abgen_20261114_110828_d1f80d/code/inline_native_recipes/message_16190_call_0_recipe_0.py)
- [Result package report](REPORT.md)
- [Provenance record](provenance.json)
- [Task benchmark comparison (`agent_scientist_vs_reference.md`)](../../../benchmark/evaluation/TASK-009/comparisons/agent_scientist_vs_reference.md)
- [Task benchmark comparison (`agent_scientist_vs_specialist.md`)](../../../benchmark/evaluation/TASK-009/comparisons/agent_scientist_vs_specialist.md)
- [Task benchmark comparison (`specialist_vs_reference.md`)](../../../benchmark/evaluation/TASK-009/comparisons/specialist_vs_reference.md)
