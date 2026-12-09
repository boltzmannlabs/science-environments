# Evaluation report — TASK-004 / run_012_abflow_diffab_20261114_110408_5c556e

- **Task ID:** `TASK-004` (`task_004_lcat_reference_fab_cdrh3_reconstruction`)
- **Run ID:** `run_012_abflow_diffab_20261114_110408_5c556e`
- **Machine-readable record:** [`evaluation.json`](evaluation.json)
- **Evaluation method:** `AI` (rubric-grounded AI scoring from archived repository evidence)
- **Evaluator:** `Nagajyothi12345`
- **Evaluation status:** `completed` — means all four stages were assessed from available repository evidence (no `null` stage scores), **even when the underlying scientific execution was `partial` or failed**. It does **not** imply that the underlying scientific run completed successfully.
- **Underlying run execution status:** `partial` (from [`provenance.json`](provenance.json); record kind: `native_chat_archive`)

## Score summary

| Stage | Classification | Label | Regression (0–10) | Score justification |
|---|---:|---|---:|---|
| `hypothesis_generation` | 1 | Valid | 8.5 | Four declared routes versus published aggregates, never merged |
| `workflow_planning` | 1 | Correct | 8.5 | Native-vs-native evaluator control planned before scoring |
| `workflow_execution` | 1 | Successful | 8.5 | Evaluator bugs fixed, 64 rescored, 327/327 contract checks |
| `outcome` | 1 | Accepted | 8.5 | All routes closed with declared limits stated in every report |

## Run context

**Record 11**  Portfolio chat linked to routes 1–4 · normal agent.
**Verified session**  `task4_1` · `20261114_110408_5c556e`.
**Chat-to-result support**  Yes.

## 1. Hypothesis generation — Valid (`classification: 1`, `regression: 8.5/10`)

**Score justification:** Four declared routes versus published aggregates, never merged

**Evidence & limitations:** Cited: [task definition](../../../tasks/TASK-004-lcat-reference-fab-cdrh3-reconstruction/task.md), [benchmark definition](../../../benchmark/definitions/TASK-004/reference.md), [workflow record](../../../runs/TASK-004/run_012_abflow_diffab_20261114_110408_5c556e/workflow.md), [execution log (`agent_scientist_log.md`)](../../../runs/TASK-004/run_012_abflow_diffab_20261114_110408_5c556e/logs/agent_scientist_log.md), [result package report](REPORT.md). Limitations: All primary stage artifacts are present in the repository.

The portfolio chat completed the four declared reconstruction routes (AbFlow pose-blind, DiffAb pose-conditioned, AntiBMPNN native-backbone, AbFlow multi-CDR) and asked how each compared with the published aggregates under a declared, never-merged protocol.

The session (task4_1, 20261114_110408_5c556e) ran the four-workflow plan for 5BV7: run_001 AbFlow H3 pose-blind under the paper's Table 1 protocol and run_004 AbFlow multi-CDR under Table 2 were completed earlier in the chat, and the hypothesis for this round was that DiffAb (codesign_single.pt, in-context, pose-conditioned) and AntiBMPNN on the native backbone (the user-authorized declared variant, Boltzmann platform) would each yield 32 H3 candidates whose AAR, CAAR, RMSD, TM, lDDT and DockQ could be scored with the authors' evaluator and compared to the published 60-case means.

## 2. Workflow planning — Correct (`classification: 1`, `regression: 8.5/10`)

**Score justification:** Native-vs-native evaluator control planned before scoring

**Evidence & limitations:** Cited: [run configuration](../../../config/tasks/TASK-004/run_012_abflow_diffab_20261114_110408_5c556e.json), [workflow record](../../../runs/TASK-004/run_012_abflow_diffab_20261114_110408_5c556e/workflow.md), [input manifest](../../../runs/TASK-004/run_012_abflow_diffab_20261114_110408_5c556e/input_manifest.json), [run code (`inline_native_recipes/message_16236_call_0_recipe_0.py`)](../../../runs/TASK-004/run_012_abflow_diffab_20261114_110408_5c556e/code/inline_native_recipes/message_16236_call_0_recipe_0.py), [execution log (`agent_scientist_log.md`)](../../../runs/TASK-004/run_012_abflow_diffab_20261114_110408_5c556e/logs/agent_scientist_log.md). Limitations: All primary stage artifacts are present in the repository.

Four configs and run trees were planned under the monoclonal.md contract, each with declared protocol differences, freeze-before-evaluate ordering and the authors' evaluator, then a task-level bundle and Table-2 rescoring.

Each of the four runs carried a full config JSON with tool_calls, parameters, payloads, execution records and fallbacks, a src tree with workflow.md, run.yaml, code, inputs and both markdown logs, and a results tree with report, candidates, shortlist, metrics, FASTA, benchmark CSVs, structures and raw. run_002 was DiffAb codesign_single.pt on H_CDR3 with 32 samples in context; run_003 was AntiBMPNN with H3 masked to GLY backbone-only. A native-versus-native control (AAR 1.0, TM 1.0) was to validate the evaluator before scoring, and the final round added Table-2 per-CDR Kabsch RMSD rescoring for run_004 and a unified lcat_results bundle.

## 3. Workflow execution — Successful (`classification: 1`, `regression: 8.5/10`)

**Score justification:** Evaluator bugs fixed, 64 rescored, 327/327 contract checks

**Evidence & limitations:** Cited: [provenance record](provenance.json), [execution log (`agent_scientist_log.md`)](../../../runs/TASK-004/run_012_abflow_diffab_20261114_110408_5c556e/logs/agent_scientist_log.md), [execution log (`execution_summary.md`)](../../../runs/TASK-004/run_012_abflow_diffab_20261114_110408_5c556e/logs/execution_summary.md), [run code (`inline_native_recipes/message_16236_call_0_recipe_0.py`)](../../../runs/TASK-004/run_012_abflow_diffab_20261114_110408_5c556e/code/inline_native_recipes/message_16236_call_0_recipe_0.py), [result package report](REPORT.md). Limitations: underlying run `execution_status` is `partial` in `provenance.json`.

DiffAb gave 32 unique H3s (AAR 0.2747) and AntiBMPNN 32 sequences (AAR 0.5526, job 6af884b7 after an insertion-code failure), three evaluator bugs were fixed and all 64 candidates rescored, then the bundle reached 327/327 contract checks.

DiffAb produced 32 unique H3s with 0 native copies and a native framework, scoring AAR 0.2747 (SD 0.0693), CAAR 0.1458, RMSD 4.55 A, TM 0.9785, lDDT 0.8956 and DockQ 0.5877. AntiBMPNN's first platform submission failed on IMGT insertion codes, a bounded sequential-renumbering recovery gave job 6af884b7239a6b9f38bec1e5 (Success, 98 s, 1 billing unit), and its 32 sequences scored AAR 0.5526 (SD 0.0671, rank-1 0.5789) and CAAR 0.3542 with structural metrics labelled trivial. Bugs fixed mid-run were graft insertion-code formatting, a model builder dropping chains and the evaluator's DockQ cwd dependency (caught by the native control, then a full rescore). run_004 was rescored with the full CDR list (H1 0.61, H2 0.53, H3 2.63, L1 0.78, L2 0.12, L3 2.08 A) and the lcat_results bundle was refreshed to 98 PDBs, 72 FASTA records and 127 checksum-verified files.

## 4. Outcome — Accepted (`classification: 1`, `regression: 8.5/10`)

**Score justification:** All routes closed with declared limits stated in every report

**Evidence & limitations:** Cited: [result package report](REPORT.md), [provenance record](provenance.json), [benchmark comparison (`agent_scientist_vs_reference.md`)](../../../benchmark/evaluation/TASK-004/comparisons/agent_scientist_vs_reference.md). Limitations: no `scientific_report.md` retained in this run directory; no structured candidate/metric CSV tables (`shortlist.csv`, `candidates.csv`, `metrics.csv`) retained in this run directory.

All four routes closed completed with declared limits: AbFlow pose-blind AAR 0.5263/DockQ 0.889, DiffAb 0.2747/0.5877, AntiBMPNN 0.5526 (structural not-comparable), multi-CDR AAR 0.4211 with H1/H2/L2 below and H3/L1/L3 above Table 2.

Final per-track values were run_001 AAR 0.5263 and DockQ 0.889, run_002 AAR 0.2747 and DockQ 0.5877, run_003 AAR 0.5526 and CAAR 0.3542 with structural metrics by-construction, and run_004 AAR 0.4211, TM 0.9593, lDDT 0.7686, DockQ 0.345 against published 0.9707/0.8151/0.4310 with per-CDR RMSD H1 0.61 (published 0.63), H2 0.53 (0.55), H3 2.63 (1.83), L1 0.78 (0.64), L2 0.12 (0.25), L3 2.08 (0.65). The monoclonal.md contract verified 327/327 with zero failures, and the honest limits (single case, protocol differences per track, no aggregate reproduction, DockQ v2 not computed) were stated in every report. Not established: pose-blind comparability of run_002 and run_003, the 60-case aggregate from this chat (reproduced separately in run_011), and any LCAT function.

## Supporting repository evidence

- [Task definition](../../../tasks/TASK-004-lcat-reference-fab-cdrh3-reconstruction/task.md)
- [Benchmark definition](../../../benchmark/definitions/TASK-004/reference.md)
- [Run configuration](../../../config/tasks/TASK-004/run_012_abflow_diffab_20261114_110408_5c556e.json)
- [Workflow record](../../../runs/TASK-004/run_012_abflow_diffab_20261114_110408_5c556e/workflow.md)
- [Input manifest](../../../runs/TASK-004/run_012_abflow_diffab_20261114_110408_5c556e/input_manifest.json)
- [Execution log (`agent_scientist_log.md`)](../../../runs/TASK-004/run_012_abflow_diffab_20261114_110408_5c556e/logs/agent_scientist_log.md)
- [Execution log (`execution_summary.md`)](../../../runs/TASK-004/run_012_abflow_diffab_20261114_110408_5c556e/logs/execution_summary.md)
- [Run code (`inline_native_recipes/message_16236_call_0_recipe_0.py`)](../../../runs/TASK-004/run_012_abflow_diffab_20261114_110408_5c556e/code/inline_native_recipes/message_16236_call_0_recipe_0.py)
- [Run code (`inline_native_recipes/message_16244_call_0_recipe_0.py`)](../../../runs/TASK-004/run_012_abflow_diffab_20261114_110408_5c556e/code/inline_native_recipes/message_16244_call_0_recipe_0.py)
- [Run code (`inline_native_recipes/message_16318_call_0_recipe_0.py`)](../../../runs/TASK-004/run_012_abflow_diffab_20261114_110408_5c556e/code/inline_native_recipes/message_16318_call_0_recipe_0.py)
- [Run code (`inline_native_recipes/message_16530_call_0_recipe_0.py`)](../../../runs/TASK-004/run_012_abflow_diffab_20261114_110408_5c556e/code/inline_native_recipes/message_16530_call_0_recipe_0.py)
- [Run code (`inline_native_recipes/message_16672_call_0_recipe_0.py`)](../../../runs/TASK-004/run_012_abflow_diffab_20261114_110408_5c556e/code/inline_native_recipes/message_16672_call_0_recipe_0.py)
- [Run code (`inline_native_recipes/message_16865_call_0_recipe_0.py`)](../../../runs/TASK-004/run_012_abflow_diffab_20261114_110408_5c556e/code/inline_native_recipes/message_16865_call_0_recipe_0.py)
- [Result package report](REPORT.md)
- [Provenance record](provenance.json)
- [Task benchmark comparison (`agent_scientist_vs_reference.md`)](../../../benchmark/evaluation/TASK-004/comparisons/agent_scientist_vs_reference.md)
- [Task benchmark comparison (`agent_scientist_vs_specialist.md`)](../../../benchmark/evaluation/TASK-004/comparisons/agent_scientist_vs_specialist.md)
- [Task benchmark comparison (`specialist_vs_reference.md`)](../../../benchmark/evaluation/TASK-004/comparisons/specialist_vs_reference.md)
