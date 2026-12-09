# Evaluation report — TASK-015 / run_007_igdesign_boltz2_20261112_115542_74ecf4

- **Task ID:** `TASK-015` (`task_015_il36r_igdesign_cdr_redesign`)
- **Run ID:** `run_007_igdesign_boltz2_20261112_115542_74ecf4`
- **Machine-readable record:** [`evaluation.json`](evaluation.json)
- **Evaluation method:** `AI` (rubric-grounded AI scoring from archived repository evidence)
- **Evaluator:** `Nagajyothi12345`
- **Evaluation status:** `completed` — means all four stages were assessed from available repository evidence (no `null` stage scores), **even when the underlying scientific execution was `partial` or failed**. It does **not** imply that the underlying scientific run completed successfully.
- **Underlying run execution status:** `partial` (from [`provenance.json`](provenance.json); record kind: `native_chat_archive`)

## Score summary

| Stage | Classification | Label | Regression (0–10) | Score justification |
|---|---:|---|---:|---|
| `hypothesis_generation` | 1 | Valid | 8.0 | self-referential by design against Boltz-2's own reference fold |
| `workflow_planning` | 1 | Correct | 8.5 | declared up front not_comparable against benchmark rows |
| `workflow_execution` | 1 | Successful | 8.5 | off-by-one found via self-check and recomputed |
| `outcome` | 1 | Accepted | 6.0 | no AAR; values not comparable to crystal-aligned record 5 |

## Run context

**Record 7**  Earlier normal-agent IgDesign + Boltz-2 chat · normal agent.
**Verified session**  `task15` · `20261112_115542_74ecf4`.
**Chat-to-result support**  Partial.

## 1. Hypothesis generation — Valid (`classification: 1`, `regression: 8.0/10`)

**Score justification:** self-referential by design against Boltz-2's own reference fold

**Evidence & limitations:** Cited: [task definition](../../../tasks/TASK-015-il36r-igdesign-cdr-redesign/task.md), [benchmark definition](../../../benchmark/definitions/TASK-015/reference.md), [workflow record](../../../runs/TASK-015/run_007_igdesign_boltz2_20261112_115542_74ecf4/workflow.md), [execution log (`agent_scientist_log.md`)](../../../runs/TASK-015/run_007_igdesign_boltz2_20261112_115542_74ecf4/logs/agent_scientist_log.md), [result package report](REPORT.md). Limitations: All primary stage artifacts are present in the repository.

A Boltzmann-workflow run of genuine IgDesign HCDR3/HCDR123 reconstruction on 6U6U followed by Boltz-2 Fv folding of the native plus top-3 per scope could show whether redesigned CDRs keep near-native loop geometry relative to Boltz-2's own reference fold.

The 12 November normal session identified 6U6U as the IL-36R extracellular D1–D2 domain in complex with the BI655130 (Spesolimab) Fab, extracted the heavy chain to locate CDR spans with 0-based IgDesign indexing, and framed a three-package run: two IgDesign runs (HCDR3 and HCDR123 masked reconstruction with native VL paired) and a Boltz-2 evaluation package `20261113_boltz2_fv_evaluation`. The structural comparison was self-referential by design: candidates superposed on the Boltz-2 reference model, not on the crystal.

## 2. Workflow planning — Correct (`classification: 1`, `regression: 8.5/10`)

**Score justification:** declared up front not_comparable against benchmark rows

**Evidence & limitations:** Cited: [run configuration](../../../config/tasks/TASK-015/run_007_igdesign_boltz2_20261112_115542_74ecf4.json), [workflow record](../../../runs/TASK-015/run_007_igdesign_boltz2_20261112_115542_74ecf4/workflow.md), [input manifest](../../../runs/TASK-015/run_007_igdesign_boltz2_20261112_115542_74ecf4/input_manifest.json), [run code (`inline_native_recipes/message_11337_call_0_recipe_0.py`)](../../../runs/TASK-015/run_007_igdesign_boltz2_20261112_115542_74ecf4/code/inline_native_recipes/message_11337_call_0_recipe_0.py), [execution log (`agent_scientist_log.md`)](../../../runs/TASK-015/run_007_igdesign_boltz2_20261112_115542_74ecf4/logs/agent_scientist_log.md). Limitations: All primary stage artifacts are present in the repository.

Boltzmann `boltz-structure-prediction` (Boltz-2) for seven Fv jobs (reference Spesolimab Fv plus top-3 shortlisted from each IgDesign run, each VH paired with native VL), local post-processing with sequence verification, superposition on the reference model over 193 framework CA atoms, and per-CDR CA RMSD.

The agent planned the run as a third package under task_015 per monoclonal.md §6 with `workflow.md`, `run.yaml` carrying all seven doc_ids, `code/`, `inputs/` and `logs/`, and declared up front that Boltz-2 is not a benchmark scRMSD predictor so the package would be marked `not_comparable` against the benchmark rows and the published ABB2/ABB3/ABB3-LM/ESMFold scRMSD would stay `not_computed`.

## 3. Workflow execution — Successful (`classification: 1`, `regression: 8.5/10`)

**Score justification:** off-by-one found via self-check and recomputed

**Evidence & limitations:** Cited: [provenance record](provenance.json), [execution log (`agent_scientist_log.md`)](../../../runs/TASK-015/run_007_igdesign_boltz2_20261112_115542_74ecf4/logs/agent_scientist_log.md), [execution log (`execution_summary.md`)](../../../runs/TASK-015/run_007_igdesign_boltz2_20261112_115542_74ecf4/logs/execution_summary.md), [run code (`inline_native_recipes/message_11337_call_0_recipe_0.py`)](../../../runs/TASK-015/run_007_igdesign_boltz2_20261112_115542_74ecf4/code/inline_native_recipes/message_11337_call_0_recipe_0.py), [result package report](REPORT.md). Limitations: underlying run `execution_status` is `partial` in `provenance.json`.

Seven Boltz-2 jobs (reference plus six candidates) all reached terminal Success in about 29 minutes; every model was sequence-verified against the submitted sequence with framework identity 100%, superposed on the Boltz-2 reference model over 193 framework CA atoms, and scored for per-CDR CA RMSD. Two execution errors were caught and recorded: one early job submitted with a wrong inline heavy chain was excluded, and a 0/1-based CDR-span off-by-one was found through the reference self-check and recomputed so that the self-check became exactly 0.0 Å.

The package closed with `results/structures/` holding seven real predicted PDBs and the benchmark rows left `not_comparable`/`not_computed` as planned. The archive under this run ID read 784 stored message rows and 0 saved-specialist delegation records; `record_kind=native_chat_archive`, `status=partial`, `original_status=cli_close`, `evidence_type=execution_record_archive`, so the gradeable deliverables are those later rebuilt under records 1, 2 and 5.

## 4. Outcome — Accepted (`classification: 1`, `regression: 6.0/10`)

**Score justification:** no AAR; values not comparable to crystal-aligned record 5

**Evidence & limitations:** Cited: [result package report](REPORT.md), [provenance record](provenance.json), [benchmark comparison (`agent_scientist_vs_reference.md`)](../../../benchmark/evaluation/TASK-015/comparisons/agent_scientist_vs_reference.md). Limitations: no `scientific_report.md` retained in this run directory; no structured candidate/metric CSV tables (`shortlist.csv`, `candidates.csv`, `metrics.csv`) retained in this run directory.

Framework-aligned CA RMSD versus the Boltz-2 reference (Å): hcdr3_032 FW 0.42 / H3 0.41 / VH 0.48; hcdr3_006 0.41 / 0.50 / 0.48; hcdr3_019 0.55 / 2.92 / 0.88; hcdr123_046 0.50 / 1.29 / 0.63; hcdr123_073 0.47 / 1.42 / 0.63; hcdr123_065 0.50 / 0.98 / 0.63.

The agent read HCDR3-only redesigns as structurally tolerated (top two HCDR3 ≈ 0.4–0.5 Å), hcdr3_019 (10-aa CDR3) as a real outlier at 2.9 Å that IgDesign CE would not flag, and HCDR123 candidates as keeping near-native loop geometry with modest scaffold shift. These values are relative to Boltz-2's own reference fold and not comparable to the crystal-aligned record-5 numbers or the published rows; no AAR against the native was computed in this session and no affinity was measured.

## Supporting repository evidence

- [Task definition](../../../tasks/TASK-015-il36r-igdesign-cdr-redesign/task.md)
- [Benchmark definition](../../../benchmark/definitions/TASK-015/reference.md)
- [Run configuration](../../../config/tasks/TASK-015/run_007_igdesign_boltz2_20261112_115542_74ecf4.json)
- [Workflow record](../../../runs/TASK-015/run_007_igdesign_boltz2_20261112_115542_74ecf4/workflow.md)
- [Input manifest](../../../runs/TASK-015/run_007_igdesign_boltz2_20261112_115542_74ecf4/input_manifest.json)
- [Execution log (`agent_scientist_log.md`)](../../../runs/TASK-015/run_007_igdesign_boltz2_20261112_115542_74ecf4/logs/agent_scientist_log.md)
- [Execution log (`execution_summary.md`)](../../../runs/TASK-015/run_007_igdesign_boltz2_20261112_115542_74ecf4/logs/execution_summary.md)
- [Run code (`inline_native_recipes/message_11337_call_0_recipe_0.py`)](../../../runs/TASK-015/run_007_igdesign_boltz2_20261112_115542_74ecf4/code/inline_native_recipes/message_11337_call_0_recipe_0.py)
- [Run code (`inline_native_recipes/message_11477_call_0_recipe_0.py`)](../../../runs/TASK-015/run_007_igdesign_boltz2_20261112_115542_74ecf4/code/inline_native_recipes/message_11477_call_0_recipe_0.py)
- [Run code (`inline_native_recipes/message_11491_call_0_recipe_0.py`)](../../../runs/TASK-015/run_007_igdesign_boltz2_20261112_115542_74ecf4/code/inline_native_recipes/message_11491_call_0_recipe_0.py)
- [Run code (`inline_native_recipes/message_11625_call_0_recipe_0.py`)](../../../runs/TASK-015/run_007_igdesign_boltz2_20261112_115542_74ecf4/code/inline_native_recipes/message_11625_call_0_recipe_0.py)
- [Run code (`inline_native_recipes/message_11629_call_0_recipe_0.py`)](../../../runs/TASK-015/run_007_igdesign_boltz2_20261112_115542_74ecf4/code/inline_native_recipes/message_11629_call_0_recipe_0.py)
- [Run code (`inline_native_recipes/message_11642_call_0_recipe_0.py`)](../../../runs/TASK-015/run_007_igdesign_boltz2_20261112_115542_74ecf4/code/inline_native_recipes/message_11642_call_0_recipe_0.py)
- [Result package report](REPORT.md)
- [Provenance record](provenance.json)
- [Task benchmark comparison (`agent_scientist_vs_reference.md`)](../../../benchmark/evaluation/TASK-015/comparisons/agent_scientist_vs_reference.md)
- [Task benchmark comparison (`agent_scientist_vs_specialist.md`)](../../../benchmark/evaluation/TASK-015/comparisons/agent_scientist_vs_specialist.md)
- [Task benchmark comparison (`specialist_vs_reference.md`)](../../../benchmark/evaluation/TASK-015/comparisons/specialist_vs_reference.md)
