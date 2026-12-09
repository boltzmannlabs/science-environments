# Evaluation report — TASK-010 / run_002_antibmpnn_boltz2_20261124_111910_e8c620

- **Task ID:** `TASK-010` (`task_010_chimera_epitope_conditioned_cdr_design`)
- **Run ID:** `run_002_antibmpnn_boltz2_20261124_111910_e8c620`
- **Machine-readable record:** [`evaluation.json`](evaluation.json)
- **Evaluation method:** `AI` (rubric-grounded AI scoring from archived repository evidence)
- **Evaluator:** `Nagajyothi12345`
- **Evaluation status:** `completed` — means all four stages were assessed from available repository evidence (no `null` stage scores), **even when the underlying scientific execution was `partial` or failed**. It does **not** imply that the underlying scientific run completed successfully.
- **Underlying run execution status:** `partial` (from [`provenance.json`](provenance.json); record kind: `native_chat_archive`)

## Score summary

| Stage | Classification | Label | Regression (0–10) | Score justification |
|---|---:|---|---:|---|
| `hypothesis_generation` | 1 | Valid | 8.0 | 75-case subset would show real structures before full run |
| `workflow_planning` | 1 | Correct | 6.0 | subset frozen but no full-run decision rules specified |
| `workflow_execution` | 1 | Successful | 5.0 | all 75 .done markers invalid; only 3-complex pilot completed |
| `outcome` | 1 | Accepted | 4.0 | no shortlist, metrics or benchmark comparison packaged |

## Run context

**Record 3**  Specialist research-and-pilot session that returned W1 DiffAb co-design READY and W2 AntiBMPNN fixed-backbone + Boltz2 CONDITIONAL through coordinator sa-0-a61b0a87, then ran a 75-case W2 pilot whose .done markers were all invalid (MSA failure) and left only a 3-complex pilot with real structures · specialist.
**Verified session**  `task10_subagent_before_discovery_20261125T050234Z` · `20261124_111910_e8c620`.
**Chat-to-result support**  Partial.

## 1. Hypothesis generation — Valid (`classification: 1`, `regression: 8.0/10`)

**Score justification:** 75-case subset would show real structures before full run

**Evidence & limitations:** Cited: [task definition](../../../tasks/TASK-010-chimera-epitope-conditioned-cdr-design/task.md), [benchmark definition](../../../benchmark/definitions/TASK-010/reference.md), [workflow record](../../../runs/TASK-010/run_002_antibmpnn_boltz2_20261124_111910_e8c620/workflow.md), [execution log (`agent_scientist_log.md`)](../../../runs/TASK-010/run_002_antibmpnn_boltz2_20261124_111910_e8c620/logs/agent_scientist_log.md), [result package report](REPORT.md). Limitations: All primary stage artifacts are present in the repository.

Two workflows could reconstruct CHIMERA-Bench CDR-H3 at case level: W1 DiffAb antigen-conditioned co-design of sequence and structure, and W2 AntiBMPNN fixed-backbone H3 design followed by Boltz2 complex prediction; a 75-case subset of the epitope-group test split would show whether either produced real structures and genuine per-case rankings before a full run.

The session opened with the full Task 010 assignment (canakinumab/IL-1β, 4g6j_H_L_A, CHIMERA-Bench) and asked the saved specialist hierarchy for research and a pilot. The expected outcome was two executable workflows plus a pilot panel with real predicted structures; the control was the held-out native complex per case.

## 2. Workflow planning — Correct (`classification: 1`, `regression: 6.0/10`)

**Score justification:** subset frozen but no full-run decision rules specified

**Evidence & limitations:** Cited: [run configuration](../../../config/tasks/TASK-010/run_002_antibmpnn_boltz2_20261124_111910_e8c620.json), [workflow record](../../../runs/TASK-010/run_002_antibmpnn_boltz2_20261124_111910_e8c620/workflow.md), [input manifest](../../../runs/TASK-010/run_002_antibmpnn_boltz2_20261124_111910_e8c620/input_manifest.json), [run code (`inline_native_recipes/message_49115_call_0_recipe_0.py`)](../../../runs/TASK-010/run_002_antibmpnn_boltz2_20261124_111910_e8c620/code/inline_native_recipes/message_49115_call_0_recipe_0.py), [execution log (`agent_scientist_log.md`)](../../../runs/TASK-010/run_002_antibmpnn_boltz2_20261124_111910_e8c620/logs/agent_scientist_log.md). Limitations: All primary stage artifacts are present in the repository.

Dispatch antibody-specialist-v2 root sa-0-44c56061 with a monoclonal-research-coordinator beneath it for antigen research, tool scouting, workflow science, benchmark analysis and evidence review; freeze the 75-case subset; run W2 AntiBMPNN + Boltz2 across the subset with .done markers per case; record a handoff_research_001.json for the later session.

The first coordinator sa-0-836a13d9 failed and lost three leaves (benchmark-analyst sa-2-79c7746b, antigen-researcher-v2 sa-0-21a0cd90, tool-scout-v2 sa-1-e8962249). MAIN retried through a second coordinator sa-0-a61b0a87, under which all five leaves completed: workflow-scientist sa-0-05d66b46, benchmark-analyst sa-2-224d13f5, antigen-researcher sa-0-b6cef756, tool-scout sa-1-7fe1df34 and evidence-reviewer sa-0-e2f89b87. MEAN and RAAD were assessed as not locally executable.

## 3. Workflow execution — Successful (`classification: 1`, `regression: 5.0/10`)

**Score justification:** all 75 .done markers invalid; only 3-complex pilot completed

**Evidence & limitations:** Cited: [provenance record](provenance.json), [execution log (`agent_scientist_log.md`)](../../../runs/TASK-010/run_002_antibmpnn_boltz2_20261124_111910_e8c620/logs/agent_scientist_log.md), [execution log (`execution_summary.md`)](../../../runs/TASK-010/run_002_antibmpnn_boltz2_20261124_111910_e8c620/logs/execution_summary.md), [run code (`inline_native_recipes/message_49115_call_0_recipe_0.py`)](../../../runs/TASK-010/run_002_antibmpnn_boltz2_20261124_111910_e8c620/code/inline_native_recipes/message_49115_call_0_recipe_0.py), [result package report](REPORT.md). Limitations: underlying run `execution_status` is `partial` in `provenance.json`.

Research returned W1 DiffAb co-design READY and W2 AntiBMPNN fixbb + Boltz2 CONDITIONAL with accept_with_notes from sa-0-e2f89b87; the W2 pilot launched 75 cases but every .done marker was invalid because the Boltz2 MSA step failed; an explicit msa: empty YAML was verified to produce real .cif and confidence artifacts (~41 s per complex); the 3-complex pilot completed with real structures; 33 "request not processed" errors interrupted the session.

MAIN's audit confirmed that W1 used num_samples 1 (one candidate per case, all design_score None) and W2 also produced one designed sample per case, so no genuine per-case pre-reference ordering existed and the old "model rank" had been computed from held-out metrics across cases. A v6 retirement mv doubled the $OUT path, so the 75 invalid .done markers were never actually moved and the log line "retired_invalid_markers n=75" was wrong; a corrective pass retired them by basename and recorded the logging error.

## 4. Outcome — Accepted (`classification: 1`, `regression: 4.0/10`)

**Score justification:** no shortlist, metrics or benchmark comparison packaged

**Evidence & limitations:** Cited: [result package report](REPORT.md), [provenance record](provenance.json), [benchmark comparison (`agent_scientist_vs_reference.md`)](../../../benchmark/evaluation/TASK-010/comparisons/agent_scientist_vs_reference.md). Limitations: no `scientific_report.md` retained in this run directory; no structured candidate/metric CSV tables (`shortlist.csv`, `candidates.csv`, `metrics.csv`) retained in this run directory.

The session produced handoff_research_001.json, tool_catalog.main_session.json and research returns under artifacts/research/{antigen,tools,workflows,benchmark,review}, plus a 3-complex W2 pilot with real Boltz2 structures; no case-level MEAN/RAAD baseline was executable and no 75-case result was claimed.

The honest state at handoff: W1 ready, W2 conditional on the MSA fix, pilot 3/75 with structures, and a documented finding that the historical per-case rankings were not generator-ranked. No shortlist, metrics or benchmark comparison was packaged for this session; the scientific result came from the later single-target run (record 1). The 75-case panel and benchmark recovery are retained as historical context only and are not aggregated into record 1.

## Supporting repository evidence

- [Task definition](../../../tasks/TASK-010-chimera-epitope-conditioned-cdr-design/task.md)
- [Benchmark definition](../../../benchmark/definitions/TASK-010/reference.md)
- [Run configuration](../../../config/tasks/TASK-010/run_002_antibmpnn_boltz2_20261124_111910_e8c620.json)
- [Workflow record](../../../runs/TASK-010/run_002_antibmpnn_boltz2_20261124_111910_e8c620/workflow.md)
- [Input manifest](../../../runs/TASK-010/run_002_antibmpnn_boltz2_20261124_111910_e8c620/input_manifest.json)
- [Execution log (`agent_scientist_log.md`)](../../../runs/TASK-010/run_002_antibmpnn_boltz2_20261124_111910_e8c620/logs/agent_scientist_log.md)
- [Execution log (`execution_summary.md`)](../../../runs/TASK-010/run_002_antibmpnn_boltz2_20261124_111910_e8c620/logs/execution_summary.md)
- [Run code (`inline_native_recipes/message_49115_call_0_recipe_0.py`)](../../../runs/TASK-010/run_002_antibmpnn_boltz2_20261124_111910_e8c620/code/inline_native_recipes/message_49115_call_0_recipe_0.py)
- [Run code (`inline_native_recipes/message_49119_call_0_recipe_0.py`)](../../../runs/TASK-010/run_002_antibmpnn_boltz2_20261124_111910_e8c620/code/inline_native_recipes/message_49119_call_0_recipe_0.py)
- [Run code (`inline_native_recipes/message_49121_call_0_recipe_0.py`)](../../../runs/TASK-010/run_002_antibmpnn_boltz2_20261124_111910_e8c620/code/inline_native_recipes/message_49121_call_0_recipe_0.py)
- [Run code (`inline_native_recipes/message_49123_call_0_recipe_0.py`)](../../../runs/TASK-010/run_002_antibmpnn_boltz2_20261124_111910_e8c620/code/inline_native_recipes/message_49123_call_0_recipe_0.py)
- [Run code (`inline_native_recipes/message_49130_call_0_recipe_0.py`)](../../../runs/TASK-010/run_002_antibmpnn_boltz2_20261124_111910_e8c620/code/inline_native_recipes/message_49130_call_0_recipe_0.py)
- [Run code (`inline_native_recipes/message_49141_call_0_recipe_0.py`)](../../../runs/TASK-010/run_002_antibmpnn_boltz2_20261124_111910_e8c620/code/inline_native_recipes/message_49141_call_0_recipe_0.py)
- [Result package report](REPORT.md)
- [Provenance record](provenance.json)
- [Task benchmark comparison (`agent_scientist_vs_reference.md`)](../../../benchmark/evaluation/TASK-010/comparisons/agent_scientist_vs_reference.md)
- [Task benchmark comparison (`agent_scientist_vs_specialist.md`)](../../../benchmark/evaluation/TASK-010/comparisons/agent_scientist_vs_specialist.md)
- [Task benchmark comparison (`specialist_vs_reference.md`)](../../../benchmark/evaluation/TASK-010/comparisons/specialist_vs_reference.md)
