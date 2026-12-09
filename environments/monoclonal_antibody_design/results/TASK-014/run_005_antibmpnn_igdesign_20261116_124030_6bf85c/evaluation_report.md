# Evaluation report — TASK-014 / run_005_antibmpnn_igdesign_20261116_124030_6bf85c

- **Task ID:** `TASK-014` (`task_014_fxi_igdesign_cdr_redesign`)
- **Run ID:** `run_005_antibmpnn_igdesign_20261116_124030_6bf85c`
- **Machine-readable record:** [`evaluation.json`](evaluation.json)
- **Evaluation method:** `AI` (rubric-grounded AI scoring from archived repository evidence)
- **Evaluator:** `Nagajyothi12345`
- **Evaluation status:** `completed` — means all four stages were assessed from available repository evidence (no `null` stage scores), **even when the underlying scientific execution was `partial` or failed**. It does **not** imply that the underlying scientific run completed successfully.
- **Underlying run execution status:** `partial` (from [`provenance.json`](provenance.json); record kind: `native_chat_archive`)

## Score summary

| Stage | Classification | Label | Regression (0–10) | Score justification |
|---|---:|---|---:|---|
| `hypothesis_generation` | 1 | Valid | 8.0 | two scientific routes measuring the task's endpoints |
| `workflow_planning` | 1 | Correct | 8.5 | predeclared CE ranking; render-time figures planned in audit |
| `workflow_execution` | 1 | Successful | 9.0 | three audit failures repaired; guide verification 57/57 |
| `outcome` | 1 | Accepted | 8.0 | MONITOR_STATE COMPLETE; gradeable bundles attached to records 1-2 |

## Run context

**Record 5**  Normal portfolio chat linked to records 1 and 2 · normal agent.
**Verified session**  `task14_1` · `20261116_124030_6bf85c`.
**Chat-to-result support**  Yes.

## 1. Hypothesis generation — Valid (`classification: 1`, `regression: 8.0/10`)

**Score justification:** two scientific routes measuring the task's endpoints

**Evidence & limitations:** Cited: [task definition](../../../tasks/TASK-014-fxi-igdesign-cdr-redesign/task.md), [benchmark definition](../../../benchmark/definitions/TASK-014/reference.md), [workflow record](../../../runs/TASK-014/run_005_antibmpnn_igdesign_20261116_124030_6bf85c/workflow.md), [execution log (`agent_scientist_log.md`)](../../../runs/TASK-014/run_005_antibmpnn_igdesign_20261116_124030_6bf85c/logs/agent_scientist_log.md), [result package report](REPORT.md). Limitations: All primary stage artifacts are present in the repository.

A rebuilt normal-agent package with genuine IgDesign masked reconstruction as the benchmark-matched lane and hosted AntiBMPNN as the fixed-backbone lane could close task 14 end-to-end with a fully audited, hash-resolved result set.

The 16 November session (`task14_1`) set out to replace the 12 November developability-only bundle with two scientific routes that actually measure the task's endpoints: run_002 IgDesign reconstruction on the released holdout checkpoints with 6HHC backbone conditioning and full antigen plus native VL conditioning, and run_001 AntiBMPNN fixed-backbone design. It verified the remapped 6HHC input (A=VL 213 residues 3–215, B=VH 214 residues 1–221, C=FXI 229 residues 388–623) against `metrics.json`, noted the positive-control KD of 101.73482451642856 as float-noise-decorated, and selected the Boltzmann-first AntiBMPNN route and open-source IgDesign while recording RF-Antibody/agcdr_diff as not selected because they redraw backbones.

## 2. Workflow planning — Correct (`classification: 1`, `regression: 8.5/10`)

**Score justification:** predeclared CE ranking; render-time figures planned in audit

**Evidence & limitations:** Cited: [run configuration](../../../config/tasks/TASK-014/run_005_antibmpnn_igdesign_20261116_124030_6bf85c.json), [workflow record](../../../runs/TASK-014/run_005_antibmpnn_igdesign_20261116_124030_6bf85c/workflow.md), [input manifest](../../../runs/TASK-014/run_005_antibmpnn_igdesign_20261116_124030_6bf85c/input_manifest.json), [run code (`inline_native_recipes/message_20356_call_0_recipe_0.py`)](../../../runs/TASK-014/run_005_antibmpnn_igdesign_20261116_124030_6bf85c/code/inline_native_recipes/message_20356_call_0_recipe_0.py), [execution log (`agent_scientist_log.md`)](../../../runs/TASK-014/run_005_antibmpnn_igdesign_20261116_124030_6bf85c/logs/agent_scientist_log.md). Limitations: All primary stage artifacts are present in the repository.

Per monoclonal.md §2 designed-strategies table: run_001 = Boltzmann AntiBMPNN fixed-backbone, run_002 = IgDesign benchmark-matched masked native reconstruction, each with its own workflow record, config, raw outputs, candidates.csv, shortlist.csv, sequences.fasta, metrics.csv, benchmark_comparison.csv and Boltz2 structures.

The agent planned 11 Boltz2 jobs (reference control plus top-5 per scope ranked by predeclared summed CE loss) with sequence echo and scRMSD self-check, a `benchmark_comparison.csv` that keeps Boltz2 values separate from the published ABB2/ABB3/ABB3-LM/ESMFold rows, and a task benchmark folder with `comparison.md`, a results figure and a workflow diagram. Later audit rounds planned to eliminate typed numerals from figures (all displayed numbers derived at render time from `metrics.json` and `candidates.csv`), de-operationalise the public diagram, and make `run.json` aliases resolvable with run-relative base paths.

## 3. Workflow execution — Successful (`classification: 1`, `regression: 9.0/10`)

**Score justification:** three audit failures repaired; guide verification 57/57

**Evidence & limitations:** Cited: [provenance record](provenance.json), [execution log (`agent_scientist_log.md`)](../../../runs/TASK-014/run_005_antibmpnn_igdesign_20261116_124030_6bf85c/logs/agent_scientist_log.md), [execution log (`execution_summary.md`)](../../../runs/TASK-014/run_005_antibmpnn_igdesign_20261116_124030_6bf85c/logs/execution_summary.md), [run code (`inline_native_recipes/message_20356_call_0_recipe_0.py`)](../../../runs/TASK-014/run_005_antibmpnn_igdesign_20261116_124030_6bf85c/code/inline_native_recipes/message_20356_call_0_recipe_0.py), [result package report](REPORT.md). Limitations: underlying run `execution_status` is `partial` in `provenance.json`.

run_002 ran four IgDesign executions (hcdr3/hcdr123 × 1-shot/best-of-100) producing 202 samples and 158 unique candidates, all mask-verified; 11 Boltz2 jobs succeeded with sequence echo 11/11 and self-check 0.000. run_001 produced 40 AntiBMPNN samples with 10 selected. The task was then closed, and three audit failures were repaired: (1) `original_config_sha256` 59be32a… matched no preserved artifact, so the recorded SHA was corrected to the authoritative `full_config.json` snapshot 20616ea5… with the bytes untouched and a provenance note; (2) every `@`-alias in `run.json` was walked with run-relative resolution and made real (ten per-label model paths, `@results/structures/`, `tool_details`, the v2 wrong-input archive, figures), with prose moved to `*_note`/`*_provenance` fields and a semicolon-joined evidence pair turned into a two-element list; (3) inventory hashes were recomputed (`run_files.csv` 2, `saved_artifacts.csv` 3) including the cascade after the audit entry was appended.

A finishing pass re-rendered `workflow_results.png` with 0 border-ink pixels and no typed numerals (run_002 AARs read from `aar.hcdr123_1shot.one_shot.overall_aar` → 0.724; means computed from `candidates.csv`, occurrence-weighted 0.558 / 0.667 over 20 samples), removed the upload receipt and s13 v1/v2/v3 lineage from the public diagram while keeping them in run evidence, and re-hashed `run_files.csv` (29 rows) and `saved_artifacts.csv` (34). Guide verification passed 57/57.

## 4. Outcome — Accepted (`classification: 1`, `regression: 8.0/10`)

**Score justification:** MONITOR_STATE COMPLETE; gradeable bundles attached to records 1-2

**Evidence & limitations:** Cited: [result package report](REPORT.md), [provenance record](provenance.json), [benchmark comparison (`agent_scientist_vs_reference.md`)](../../../benchmark/evaluation/TASK-014/comparisons/agent_scientist_vs_reference.md). Limitations: no `scientific_report.md` retained in this run directory; no structured candidate/metric CSV tables (`shortlist.csv`, `candidates.csv`, `metrics.csv`) retained in this run directory.

Scientific endpoints are those of records 1 and 2: IgDesign HCDR3 best-of-100 0.846 (1-shot 0.692), HCDR123 best-of-100 0.793 overall (HCDR1 0.750 / HCDR2 0.750 / HCDR3 0.846), 1-shot 0.724; AntiBMPNN best-of-20 0.6923 / 0.7241; best candidate t014r002_hcdr3_best100_012 at HCDR3 1.314 Å / Fv 0.438 Å, directional only against published ABB2 controls.

What this record adds is the closure and audit evidence: the s13 discrepancy was resolved, packaging was verified, and the task reached `MONITOR_STATE: COMPLETE`. The archive under this run ID is `record_kind=native_chat_archive`, `evidence_type=execution_record_archive`, `status=partial` (`original_status=cli_close`); the gradeable result bundles are attached to records 1 and 2, which this chat produced and audited. No affinity was measured, and Boltz2 deviations remain relative to the predicted native.

## Supporting repository evidence

- [Task definition](../../../tasks/TASK-014-fxi-igdesign-cdr-redesign/task.md)
- [Benchmark definition](../../../benchmark/definitions/TASK-014/reference.md)
- [Run configuration](../../../config/tasks/TASK-014/run_005_antibmpnn_igdesign_20261116_124030_6bf85c.json)
- [Workflow record](../../../runs/TASK-014/run_005_antibmpnn_igdesign_20261116_124030_6bf85c/workflow.md)
- [Input manifest](../../../runs/TASK-014/run_005_antibmpnn_igdesign_20261116_124030_6bf85c/input_manifest.json)
- [Execution log (`agent_scientist_log.md`)](../../../runs/TASK-014/run_005_antibmpnn_igdesign_20261116_124030_6bf85c/logs/agent_scientist_log.md)
- [Execution log (`execution_summary.md`)](../../../runs/TASK-014/run_005_antibmpnn_igdesign_20261116_124030_6bf85c/logs/execution_summary.md)
- [Run code (`inline_native_recipes/message_20356_call_0_recipe_0.py`)](../../../runs/TASK-014/run_005_antibmpnn_igdesign_20261116_124030_6bf85c/code/inline_native_recipes/message_20356_call_0_recipe_0.py)
- [Run code (`inline_native_recipes/message_20365_call_0_recipe_0.py`)](../../../runs/TASK-014/run_005_antibmpnn_igdesign_20261116_124030_6bf85c/code/inline_native_recipes/message_20365_call_0_recipe_0.py)
- [Run code (`inline_native_recipes/message_21114_call_0_recipe_0.py`)](../../../runs/TASK-014/run_005_antibmpnn_igdesign_20261116_124030_6bf85c/code/inline_native_recipes/message_21114_call_0_recipe_0.py)
- [Run code (`inline_native_recipes/message_21303_call_0_recipe_0.py`)](../../../runs/TASK-014/run_005_antibmpnn_igdesign_20261116_124030_6bf85c/code/inline_native_recipes/message_21303_call_0_recipe_0.py)
- [Run code (`inline_native_recipes/message_21305_call_0_recipe_0.py`)](../../../runs/TASK-014/run_005_antibmpnn_igdesign_20261116_124030_6bf85c/code/inline_native_recipes/message_21305_call_0_recipe_0.py)
- [Run code (`inline_native_recipes/message_21341_call_0_recipe_0.py`)](../../../runs/TASK-014/run_005_antibmpnn_igdesign_20261116_124030_6bf85c/code/inline_native_recipes/message_21341_call_0_recipe_0.py)
- [Result package report](REPORT.md)
- [Provenance record](provenance.json)
- [Task benchmark comparison (`agent_scientist_vs_reference.md`)](../../../benchmark/evaluation/TASK-014/comparisons/agent_scientist_vs_reference.md)
- [Task benchmark comparison (`agent_scientist_vs_specialist.md`)](../../../benchmark/evaluation/TASK-014/comparisons/agent_scientist_vs_specialist.md)
- [Task benchmark comparison (`specialist_vs_reference.md`)](../../../benchmark/evaluation/TASK-014/comparisons/specialist_vs_reference.md)
