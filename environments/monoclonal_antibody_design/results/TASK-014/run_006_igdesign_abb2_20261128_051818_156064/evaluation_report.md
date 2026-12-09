# Evaluation report — TASK-014 / run_006_igdesign_abb2_20261128_051818_156064

- **Task ID:** `TASK-014` (`task_014_fxi_igdesign_cdr_redesign`)
- **Run ID:** `run_006_igdesign_abb2_20261128_051818_156064`
- **Machine-readable record:** [`evaluation.json`](evaluation.json)
- **Evaluation method:** `AI` (rubric-grounded AI scoring from archived repository evidence)
- **Evaluator:** `Nagajyothi12345`
- **Evaluation status:** `completed` — means all four stages were assessed from available repository evidence (no `null` stage scores), **even when the underlying scientific execution was `partial` or failed**. It does **not** imply that the underlying scientific run completed successfully.
- **Underlying run execution status:** `partial` (from [`provenance.json`](provenance.json); record kind: `native_chat_archive`)

## Score summary

| Stage | Classification | Label | Regression (0–10) | Score justification |
|---|---:|---|---:|---|
| `hypothesis_generation` | 1 | Valid | 8.5 | ABB2/ABB3 against experimental 6HHC from existing pool |
| `workflow_planning` | 1 | Correct | 9.0 | frozen fourteen-stage plan; G1 freeze after CONDITIONAL NO-GO |
| `workflow_execution` | 1 | Successful | 9.0 | 242 QC-pass sequences; 15/15 echoes; review closed |
| `outcome` | 1 | Accepted | 8.0 | archive claims no new generation or benchmark run |

## Run context

**Record 6**  Linked specialist alternatives chat for record 3 · specialist.
**Verified session**  `task14_subagent` · `20261128_051818_156064`.
**Chat-to-result support**  Yes · record 3.

## 1. Hypothesis generation — Valid (`classification: 1`, `regression: 8.5/10`)

**Score justification:** ABB2/ABB3 against experimental 6HHC from existing pool

**Evidence & limitations:** Cited: [task definition](../../../tasks/TASK-014-fxi-igdesign-cdr-redesign/task.md), [benchmark definition](../../../benchmark/definitions/TASK-014/reference.md), [workflow record](../../../runs/TASK-014/run_006_igdesign_abb2_20261128_051818_156064/workflow.md), [execution log (`agent_scientist_log.md`)](../../../runs/TASK-014/run_006_igdesign_abb2_20261128_051818_156064/logs/agent_scientist_log.md), [result package report](REPORT.md). Limitations: All primary stage artifacts are present in the repository.

The phase-1 specialist bundle (genuine IgDesign reconstruction, hosted AntiBMPNN, ABB3-local matched evaluation) could be preserved byte-for-byte while a separately ledgered alternatives phase researched and ran ABB2/ABB3 evaluation against the experimental 6HHC geometry.

The `task14_subagent` session's first phase asked whether genuine local IgDesign (pinned 70431eef, fp16 loader) and hosted AntiBMPNN could generate Osocimab HCDR variants whose ABB3-local Fv folds approach the native, with Boltz2 retained as a pending branch. When the 15 Boltz2 jobs stayed pending, the session opened the `alternatives_20261128T170632Z` phase whose hypothesis was that ABB2 and ABB3 onehot folds scored against the experimental 6HHC crystal Fv could give a matched structural answer from the existing pool. This archive record (`run_006`) is the repackaged view of that whole conversation and the phase-1 bundle it references.

## 2. Workflow planning — Correct (`classification: 1`, `regression: 9.0/10`)

**Score justification:** frozen fourteen-stage plan; G1 freeze after CONDITIONAL NO-GO

**Evidence & limitations:** Cited: [run configuration](../../../config/tasks/TASK-014/run_006_igdesign_abb2_20261128_051818_156064.json), [workflow record](../../../runs/TASK-014/run_006_igdesign_abb2_20261128_051818_156064/workflow.md), [input manifest](../../../runs/TASK-014/run_006_igdesign_abb2_20261128_051818_156064/input_manifest.json), [run code (`inline_native_recipes/message_64704_call_0_recipe_0.py`)](../../../runs/TASK-014/run_006_igdesign_abb2_20261128_051818_156064/code/inline_native_recipes/message_64704_call_0_recipe_0.py), [execution log (`agent_scientist_log.md`)](../../../runs/TASK-014/run_006_igdesign_abb2_20261128_051818_156064/logs/agent_scientist_log.md). Limitations: All primary stage artifacts are present in the repository.

A frozen plan (`execution/frozen_plan.json`) with fourteen stages across WF-A, WF-B, WF-C and WF-D (PREP, FREEZE, CTRL, A3_1, A3_100, A123_1, A123_100, B_DESIGN, C_DESIGN, QC, EVAL_AAR, BOLTZ2, EVAL_SCRMSD, BUNDLE), a prospective benchmark protocol (`research/benchmark_protocol.md`, status PROSPECTIVE, sha256-pinned inputs) and a G1 freeze after a reviewer CONDITIONAL NO-GO.

WF-A was fixed at four configs (HCDR3/HCDR123 × 1-shot seed 0 n=1 and best-of-100 seed 1 n=100), 10×10×1 grid, temperature 0.5, light-chain and antigen conditioning on; WF-C at hosted AntiBMPNN with two accepted jobs (doc 6b0a69d8f6e78e99d59f77d2 for HCDR3 97–109 and 6b0a69e7a107027e78aba300 for HCDR123, generation_count=20 each); WF-B hosted IgDesign retained as comparative-only because the installed contract has no scope selector. Controls were the unmodified Osocimab VH/VL (AAR 1.0 by definition, native key kept in the evaluator) and a Boltz2 self-anchor of 0.0 Å. The research leaves (antigen `rcsb_6hhc`, tool scout, workflow scientist, benchmark analyst) were captured under `alternatives_20261128t170632z/research/`.

## 3. Workflow execution — Successful (`classification: 1`, `regression: 9.0/10`)

**Score justification:** 242 QC-pass sequences; 15/15 echoes; review closed

**Evidence & limitations:** Cited: [provenance record](provenance.json), [execution log (`agent_scientist_log.md`)](../../../runs/TASK-014/run_006_igdesign_abb2_20261128_051818_156064/logs/agent_scientist_log.md), [execution log (`execution_summary.md`)](../../../runs/TASK-014/run_006_igdesign_abb2_20261128_051818_156064/logs/execution_summary.md), [run code (`inline_native_recipes/message_64704_call_0_recipe_0.py`)](../../../runs/TASK-014/run_006_igdesign_abb2_20261128_051818_156064/code/inline_native_recipes/message_64704_call_0_recipe_0.py), [result package report](REPORT.md). Limitations: underlying run `execution_status` is `partial` in `provenance.json`.

Phase 1 executed WF-A with 202 samples all QC-pass, WF-C with 40 samples all QC-pass, and the ABB3-local evaluation (ABodyBuilder3 onehot plddt-loss single checkpoint, sha256 421aa6c5…, commit 18e4058, Fv-only): native self-check 0.0 Å on all five regions, 15/15 sequence echoes matched. The Boltz2 branch accepted 15 jobs (`boltz2_doc_ids.json`), the foreground wait was stopped after prolonged pending, and no resubmission, cancellation or poll script was used. QC passed all 242 generated sequences.

The alternatives phase then ran the Arm A/Arm B panel through ABB2 and ABB3 against 6HHC as recorded in record 3. The final review (`review/final_result_review.json`, `final_manifest.json`) and the 15-member frozen panel (1 native + 14 distinct) were closed with `fxi_results/report.md` as the phase-1 entry point. The `run_006` archive (`REPORT.md`) read 508 stored message rows and 44 saved-specialist delegation records, and `related_scientific_runs` points to `run_003_specialist_20261130` as the original package for this exact native session.

## 4. Outcome — Accepted (`classification: 1`, `regression: 8.0/10`)

**Score justification:** archive claims no new generation or benchmark run

**Evidence & limitations:** Cited: [result package report](REPORT.md), [provenance record](provenance.json), [benchmark comparison (`agent_scientist_vs_reference.md`)](../../../benchmark/evaluation/TASK-014/comparisons/agent_scientist_vs_reference.md). Limitations: no `scientific_report.md` retained in this run directory; no structured candidate/metric CSV tables (`shortlist.csv`, `candidates.csv`, `metrics.csv`) retained in this run directory.

Phase-1 numbers: HCDR3 1-shot 0.6923 / best-of-100 0.8462; HCDR123 0.7241 / 0.7931; AntiBMPNN best-of-20 0.6923 / 0.7241. ABB3-local best whole-Fv candidate t014sub_ig_hcdr3_best100_s084 at Fv 0.2496 Å and HCDR3 0.3791 Å with AAR 0.8462, native reference 0.0 Å by construction. Alternatives-phase numbers (ABB2 0.5627 → 0.5272 Å; ABB3 0.8405 → 0.8643 Å) are recorded in record 3.

The phase-1 report states these ABB3-local values are not Boltz2 and not paper-equivalent, and that no Boltz2 structural value appears. The archive `run_006` is `status=partial`, `original_status=cli_close`, `evidence_type=execution_record_archive`, with lineage "New archive view of an existing conversation; not a new candidate-generation or benchmark run"; its interpretation limits exclude new candidate generation, benchmark wins, experimental validation and a controlled base-versus-specialist comparison. What this record concretely holds is the frozen plan, the G1 freeze, the prospective protocol, the research leaf records and the phase-1 result tree that record 3's alternatives phase extended.


**Table key.** 1 means the stage fully meets the task requirements. 0 means some requirement is unmet or unverified. The score table shows partial credit.

## Supporting repository evidence

- [Task definition](../../../tasks/TASK-014-fxi-igdesign-cdr-redesign/task.md)
- [Benchmark definition](../../../benchmark/definitions/TASK-014/reference.md)
- [Run configuration](../../../config/tasks/TASK-014/run_006_igdesign_abb2_20261128_051818_156064.json)
- [Workflow record](../../../runs/TASK-014/run_006_igdesign_abb2_20261128_051818_156064/workflow.md)
- [Input manifest](../../../runs/TASK-014/run_006_igdesign_abb2_20261128_051818_156064/input_manifest.json)
- [Execution log (`agent_scientist_log.md`)](../../../runs/TASK-014/run_006_igdesign_abb2_20261128_051818_156064/logs/agent_scientist_log.md)
- [Execution log (`execution_summary.md`)](../../../runs/TASK-014/run_006_igdesign_abb2_20261128_051818_156064/logs/execution_summary.md)
- [Run code (`inline_native_recipes/message_64704_call_0_recipe_0.py`)](../../../runs/TASK-014/run_006_igdesign_abb2_20261128_051818_156064/code/inline_native_recipes/message_64704_call_0_recipe_0.py)
- [Run code (`inline_native_recipes/message_64707_call_0_recipe_0.py`)](../../../runs/TASK-014/run_006_igdesign_abb2_20261128_051818_156064/code/inline_native_recipes/message_64707_call_0_recipe_0.py)
- [Run code (`inline_native_recipes/message_64716_call_0_recipe_0.py`)](../../../runs/TASK-014/run_006_igdesign_abb2_20261128_051818_156064/code/inline_native_recipes/message_64716_call_0_recipe_0.py)
- [Run code (`inline_native_recipes/message_64721_call_0_recipe_0.py`)](../../../runs/TASK-014/run_006_igdesign_abb2_20261128_051818_156064/code/inline_native_recipes/message_64721_call_0_recipe_0.py)
- [Run code (`inline_native_recipes/message_64732_call_0_recipe_0.py`)](../../../runs/TASK-014/run_006_igdesign_abb2_20261128_051818_156064/code/inline_native_recipes/message_64732_call_0_recipe_0.py)
- [Run code (`inline_native_recipes/message_64736_call_0_recipe_0.py`)](../../../runs/TASK-014/run_006_igdesign_abb2_20261128_051818_156064/code/inline_native_recipes/message_64736_call_0_recipe_0.py)
- [Result package report](REPORT.md)
- [Provenance record](provenance.json)
- [Task benchmark comparison (`agent_scientist_vs_reference.md`)](../../../benchmark/evaluation/TASK-014/comparisons/agent_scientist_vs_reference.md)
- [Task benchmark comparison (`agent_scientist_vs_specialist.md`)](../../../benchmark/evaluation/TASK-014/comparisons/agent_scientist_vs_specialist.md)
- [Task benchmark comparison (`specialist_vs_reference.md`)](../../../benchmark/evaluation/TASK-014/comparisons/specialist_vs_reference.md)
