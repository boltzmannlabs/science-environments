# Evaluation report — TASK-015 / run_008_igdesign_antibmpnn_20261116_125045_02d20c

- **Task ID:** `TASK-015` (`task_015_il36r_igdesign_cdr_redesign`)
- **Run ID:** `run_008_igdesign_antibmpnn_20261116_125045_02d20c`
- **Machine-readable record:** [`evaluation.json`](evaluation.json)
- **Evaluation method:** `AI` (rubric-grounded AI scoring from archived repository evidence)
- **Evaluator:** `Nagajyothi12345`
- **Evaluation status:** `completed` — means all four stages were assessed from available repository evidence (no `null` stage scores), **even when the underlying scientific execution was `partial` or failed**. It does **not** imply that the underlying scientific run completed successfully.
- **Underlying run execution status:** `partial` (from [`provenance.json`](provenance.json); record kind: `native_chat_archive`)

## Score summary

| Stage | Classification | Label | Regression (0–10) | Score justification |
|---|---:|---|---:|---|
| `hypothesis_generation` | 1 | Valid | 8.5 | crystal-aligned evaluation replacing self-referential comparison |
| `workflow_planning` | 1 | Correct | 9.0 | audit plan required grounded numbers only; exact five keys |
| `workflow_execution` | 1 | Successful | 9.0 | 74/74 checks PASS; one data fix; MONITOR_STATE COMPLETE |
| `outcome` | 1 | Accepted | 8.5 | verified CHECKSUMS bundle; none below native disclosed |

## Run context

**Record 8**  Normal portfolio chat linked to records 1–5 · normal agent.
**Verified session**  `task15_1` · `20261116_125045_02d20c`.
**Chat-to-result support**  Yes.

## 1. Hypothesis generation — Valid (`classification: 1`, `regression: 8.5/10`)

**Score justification:** crystal-aligned evaluation replacing self-referential comparison

**Evidence & limitations:** Cited: [task definition](../../../tasks/TASK-015-il36r-igdesign-cdr-redesign/task.md), [benchmark definition](../../../benchmark/definitions/TASK-015/reference.md), [workflow record](../../../runs/TASK-015/run_008_igdesign_antibmpnn_20261116_125045_02d20c/workflow.md), [execution log (`agent_scientist_log.md`)](../../../runs/TASK-015/run_008_igdesign_antibmpnn_20261116_125045_02d20c/logs/agent_scientist_log.md), [result package report](REPORT.md). Limitations: All primary stage artifacts are present in the repository.

A rebuilt normal-agent portfolio of five runs (IgDesign HCDR3 and HCDR123 reconstruction, AntiBMPNN HCDR3 and HCDR123 redesign, and a 13-member Boltz-2 panel) could close task 15 end-to-end with a fully audited, hash-resolved bundle.

The 16 November session set out to replace the 12 November self-referential Boltz-2 comparison with a crystal-aligned evaluation against the 6U6U Fv and to carry the four generation routes as separate, comparable runs. It asked whether the AntiBMPNN routes keep the VL and mask integrity, whether IgDesign recovery matches the 12 November results, and whether any candidate beats the native control's own Boltz-2 deviation; the native was the control in every comparison.

## 2. Workflow planning — Correct (`classification: 1`, `regression: 9.0/10`)

**Score justification:** audit plan required grounded numbers only; exact five keys

**Evidence & limitations:** Cited: [run configuration](../../../config/tasks/TASK-015/run_008_igdesign_antibmpnn_20261116_125045_02d20c.json), [workflow record](../../../runs/TASK-015/run_008_igdesign_antibmpnn_20261116_125045_02d20c/workflow.md), [input manifest](../../../runs/TASK-015/run_008_igdesign_antibmpnn_20261116_125045_02d20c/input_manifest.json), [run code (`inline_native_recipes/message_20614_call_0_recipe_0.py`)](../../../runs/TASK-015/run_008_igdesign_antibmpnn_20261116_125045_02d20c/code/inline_native_recipes/message_20614_call_0_recipe_0.py), [execution log (`agent_scientist_log.md`)](../../../runs/TASK-015/run_008_igdesign_antibmpnn_20261116_125045_02d20c/logs/agent_scientist_log.md). Limitations: All primary stage artifacts are present in the repository.

Per monoclonal.md §2: runs 001/002 IgDesign reconstruction with separate 1-shot and 100-sample configs, runs 003/004 AntiBMPNN fixed-backbone with 40 samples each and three-member panels, run 005 Boltz-2 panel of 13 (reference plus top-3 per route) with framework Kabsch onto 6U6U and per-region deviation, `benchmark_comparison.csv` keeping Boltz-2 and raw AAR separate from the published rows, and a task benchmark folder with `comparison.md`, `figures/results_comparison.png` and `figures/workflow_results.png`.

The audit plan required exactly two logs per run, configs with exactly five keys, `run.yaml` carrying current SHA-256 of `run.json` and the config, portable `@src/@results` links, complete `execution_records/` (`full_config.json`, `tool_details.json`, `run_files.csv`, `observable_events.jsonl`), `saved_artifacts.csv`, `workflow.md`, and reports with grounded numbers only.

## 3. Workflow execution — Successful (`classification: 1`, `regression: 9.0/10`)

**Score justification:** 74/74 checks PASS; one data fix; MONITOR_STATE COMPLETE

**Evidence & limitations:** Cited: [provenance record](provenance.json), [execution log (`agent_scientist_log.md`)](../../../runs/TASK-015/run_008_igdesign_antibmpnn_20261116_125045_02d20c/logs/agent_scientist_log.md), [execution log (`execution_summary.md`)](../../../runs/TASK-015/run_008_igdesign_antibmpnn_20261116_125045_02d20c/logs/execution_summary.md), [run code (`inline_native_recipes/message_20614_call_0_recipe_0.py`)](../../../runs/TASK-015/run_008_igdesign_antibmpnn_20261116_125045_02d20c/code/inline_native_recipes/message_20614_call_0_recipe_0.py), [result package report](REPORT.md). Limitations: underlying run `execution_status` is `partial` in `provenance.json`.

The panel of 13 Fv members was built from the top candidates of runs 001–004 and submitted as 13 Bolt-2 jobs, all reaching Success; the VL transcription-error job (doc 6afb1723d29658acc30565dd) was excluded and corrected as 6afb1748d29658acc30565ea with the exclusion in `job_map.json`. Typed-payload audit verified all 13 submissions. AntiBMPNN produced 80/80 mask-verified sequences across the two scopes.

The audit closed with 74/74 checks PASS and one data fix: run_004's best-sample claim corrected to sample 17 at 0.7115 (the earlier 0.8013/sample 29 was unverified). A code-review finding on a defective `sha()` command was resolved (the bad command had already timed out; no stray process; all hashes re-verified current) and no scientific jobs were rerun. `MONITOR_STATE: COMPLETE`. The archive under this run ID read 470 stored message rows and 0 delegation records (`record_kind=native_chat_archive`, `status=partial`, `original_status=cli_close`); the result bundles it produced and audited are attached to records 1–5.

## 4. Outcome — Accepted (`classification: 1`, `regression: 8.5/10`)

**Score justification:** verified CHECKSUMS bundle; none below native disclosed

**Evidence & limitations:** Cited: [result package report](REPORT.md), [provenance record](provenance.json), [benchmark comparison (`agent_scientist_vs_reference.md`)](../../../benchmark/evaluation/TASK-015/comparisons/agent_scientist_vs_reference.md). Limitations: no `scientific_report.md` retained in this run directory; no structured candidate/metric CSV tables (`shortlist.csv`, `candidates.csv`, `metrics.csv`) retained in this run directory.

IgDesign HCDR3 AAR 0.583/0.833 (1-shot/best-100); HCDR123 best-100 per-CDR 1.000/0.750/0.833; AntiBMPNN 80/80 mask-verified; Boltz-2 panel of 13 with reference floor 0.318 Å, best candidate antibmpnn_hcdr3_top3 at 0.402 Å and 12 ranked candidates, none below the native.

What this record adds is closure evidence: five runs packaged under the same hash-resolved scheme, 74/74 audit checks, one grounded-number correction in run_004, and a verified CHECKSUMS bundle at `results/task_015_il36r_igdesign_cdr_redesign/il36r_results/`. One memory-consolidation write failed on the character budget (repo artifacts carry the record). Not established: any candidate below the native control, published-row comparability, binding or function.

## Supporting repository evidence

- [Task definition](../../../tasks/TASK-015-il36r-igdesign-cdr-redesign/task.md)
- [Benchmark definition](../../../benchmark/definitions/TASK-015/reference.md)
- [Run configuration](../../../config/tasks/TASK-015/run_008_igdesign_antibmpnn_20261116_125045_02d20c.json)
- [Workflow record](../../../runs/TASK-015/run_008_igdesign_antibmpnn_20261116_125045_02d20c/workflow.md)
- [Input manifest](../../../runs/TASK-015/run_008_igdesign_antibmpnn_20261116_125045_02d20c/input_manifest.json)
- [Execution log (`agent_scientist_log.md`)](../../../runs/TASK-015/run_008_igdesign_antibmpnn_20261116_125045_02d20c/logs/agent_scientist_log.md)
- [Execution log (`execution_summary.md`)](../../../runs/TASK-015/run_008_igdesign_antibmpnn_20261116_125045_02d20c/logs/execution_summary.md)
- [Run code (`inline_native_recipes/message_20614_call_0_recipe_0.py`)](../../../runs/TASK-015/run_008_igdesign_antibmpnn_20261116_125045_02d20c/code/inline_native_recipes/message_20614_call_0_recipe_0.py)
- [Run code (`inline_native_recipes/message_20616_call_0_recipe_0.py`)](../../../runs/TASK-015/run_008_igdesign_antibmpnn_20261116_125045_02d20c/code/inline_native_recipes/message_20616_call_0_recipe_0.py)
- [Run code (`inline_native_recipes/message_20768_call_1_recipe_0.py`)](../../../runs/TASK-015/run_008_igdesign_antibmpnn_20261116_125045_02d20c/code/inline_native_recipes/message_20768_call_1_recipe_0.py)
- [Run code (`inline_native_recipes/message_20775_call_0_recipe_0.py`)](../../../runs/TASK-015/run_008_igdesign_antibmpnn_20261116_125045_02d20c/code/inline_native_recipes/message_20775_call_0_recipe_0.py)
- [Run code (`inline_native_recipes/message_20779_call_0_recipe_0.py`)](../../../runs/TASK-015/run_008_igdesign_antibmpnn_20261116_125045_02d20c/code/inline_native_recipes/message_20779_call_0_recipe_0.py)
- [Run code (`inline_native_recipes/message_20785_call_0_recipe_0.py`)](../../../runs/TASK-015/run_008_igdesign_antibmpnn_20261116_125045_02d20c/code/inline_native_recipes/message_20785_call_0_recipe_0.py)
- [Result package report](REPORT.md)
- [Provenance record](provenance.json)
- [Task benchmark comparison (`agent_scientist_vs_reference.md`)](../../../benchmark/evaluation/TASK-015/comparisons/agent_scientist_vs_reference.md)
- [Task benchmark comparison (`agent_scientist_vs_specialist.md`)](../../../benchmark/evaluation/TASK-015/comparisons/agent_scientist_vs_specialist.md)
- [Task benchmark comparison (`specialist_vs_reference.md`)](../../../benchmark/evaluation/TASK-015/comparisons/specialist_vs_reference.md)
