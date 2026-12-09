# Evaluation report — TASK-013 / run_004_antibmpnn_esmfold_20261112_115034_7a22bc

- **Task ID:** `TASK-013` (`task_013_c5_igdesign_cdr_redesign`)
- **Run ID:** `run_004_antibmpnn_esmfold_20261112_115034_7a22bc`
- **Machine-readable record:** [`evaluation.json`](evaluation.json)
- **Evaluation method:** `AI` (rubric-grounded AI scoring from archived repository evidence)
- **Evaluator:** `Nagajyothi12345`
- **Evaluation status:** `completed` — means all four stages were assessed from available repository evidence (no `null` stage scores), **even when the underlying scientific execution was `partial` or failed**. It does **not** imply that the underlying scientific run completed successfully.
- **Underlying run execution status:** `partial` (from [`provenance.json`](provenance.json); record kind: `native_chat_archive`)

## Score summary

| Stage | Classification | Label | Regression (0–10) | Score justification |
|---|---:|---|---:|---|
| `hypothesis_generation` | 1 | Valid | 9.0 | geometry stays under 2 A from native, pre-decided |
| `workflow_planning` | 1 | Correct | 8.5 | submission gated on approval; benchmark's own ESMFold protocol planned |
| `workflow_execution` | 1 | Successful | 6.5 | 12 failed ESMFold iterations plus session aborts before clean run |
| `outcome` | 1 | Accepted | 7.0 | all under 2 A screen; designed-variant recovery not reported here |

## Run context

**Record 5**  Normal chat linked to record 1 · normal agent.
**Verified session**  `task13` · `20261112_115034_7a22bc`.
**Chat-to-result support**  Yes · record 1.

## 1. Hypothesis generation — Valid (`classification: 1`, `regression: 9.0/10`)

**Score justification:** geometry stays under 2 A from native, pre-decided

**Evidence & limitations:** Cited: [task definition](../../../tasks/TASK-013-c5-igdesign-cdr-redesign/task.md), [benchmark definition](../../../benchmark/definitions/TASK-013/reference.md), [workflow record](../../../runs/TASK-013/run_004_antibmpnn_esmfold_20261112_115034_7a22bc/workflow.md), [execution log (`agent_scientist_log.md`)](../../../runs/TASK-013/run_004_antibmpnn_esmfold_20261112_115034_7a22bc/logs/agent_scientist_log.md), [result package report](REPORT.md). Limitations: All primary stage artifacts are present in the repository.

The Nov 12 session set out to audit the task's released benchmark data first, then run AntiBMPNN on the 5I5K Fab–C5 complex in the two declared scopes and score recovery plus two structural tracks against the native.

The opening request was to run task_013 by the `monoclonal.md` instructions with Boltzmann tools first. The agent verified the released `Eculizumab-C5.csv` (198 rows: 1 positive control, 68 SAbDab, 129 inverse-folding; 130 HCDR3-only and 67 HCDR123 designed rows; SHA-256 `787d4406…` matching the benchmark), extracted the full VH/VL from PDB 5I5K with CDRs matching the CSV exactly, and computed AAR from the released data before any design: HCDR3-only 1-shot 0.4828 over 62 and HCDR123 1-shot values over 67. The design hypothesis was that AntiBMPNN at 100 sequences per scope on H:97–111 and H:26–33/51–58/97–111 would produce in-mask, length-preserving variants whose ESMFold Fv geometry stays under 2 Å from the native model.

## 2. Workflow planning — Correct (`classification: 1`, `regression: 8.5/10`)

**Score justification:** submission gated on approval; benchmark's own ESMFold protocol planned

**Evidence & limitations:** Cited: [run configuration](../../../config/tasks/TASK-013/run_004_antibmpnn_esmfold_20261112_115034_7a22bc.json), [workflow record](../../../runs/TASK-013/run_004_antibmpnn_esmfold_20261112_115034_7a22bc/workflow.md), [input manifest](../../../runs/TASK-013/run_004_antibmpnn_esmfold_20261112_115034_7a22bc/input_manifest.json), [run code (`inline_native_recipes/message_11361_call_0_recipe_0.py`)](../../../runs/TASK-013/run_004_antibmpnn_esmfold_20261112_115034_7a22bc/code/inline_native_recipes/message_11361_call_0_recipe_0.py), [execution log (`agent_scientist_log.md`)](../../../runs/TASK-013/run_004_antibmpnn_esmfold_20261112_115034_7a22bc/logs/agent_scientist_log.md). Limitations: All primary stage artifacts are present in the repository.

Six steps: verify inputs, design with AntiBMPNN through the Boltzmann platform, compute per-CDR AAR, run a Boltz2 Fv track, run a benchmark-matching local ESMFold track, then rank and package.

The Boltzmann upload of `eculizumab_c5_complex.pdb` returned partial validation (coordinate syntax passed; chain selection and scientific suitability not auto-verified), so submission was gated on user approval with `allow_partial_validation=true`; the approval was asked twice and timed out both times before the user later said to run end to end and take the recommended option. The two AntiBMPNN jobs were scoped as HCDR3-only (doc `6af6b120…`, H:97–111) and HCDR123 (doc `6af6b13e…`, H:26–33,51–58,97–111), 100 sequences each. The ESMFold track was planned as the benchmark's own protocol: esm2_3B in fp32 on the local RTX 3090, one model load for native plus six shortlisted candidates folded identically as VH-(G4S)3-VL, Kabsch Cα RMSD against the native model, with a <2 Å structural-consistency screen.

## 3. Workflow execution — Successful (`classification: 1`, `regression: 6.5/10`)

**Score justification:** 12 failed ESMFold iterations plus session aborts before clean run

**Evidence & limitations:** Cited: [provenance record](provenance.json), [execution log (`agent_scientist_log.md`)](../../../runs/TASK-013/run_004_antibmpnn_esmfold_20261112_115034_7a22bc/logs/agent_scientist_log.md), [execution log (`execution_summary.md`)](../../../runs/TASK-013/run_004_antibmpnn_esmfold_20261112_115034_7a22bc/logs/execution_summary.md), [run code (`inline_native_recipes/message_11361_call_0_recipe_0.py`)](../../../runs/TASK-013/run_004_antibmpnn_esmfold_20261112_115034_7a22bc/code/inline_native_recipes/message_11361_call_0_recipe_0.py), [result package report](REPORT.md). Limitations: underlying run `execution_status` is `partial` in `provenance.json`.

Constraints passed 200/200 (VL untouched, edits in mask, length kept); Boltz2 Fv scRMSD came out at 0.48–0.64 Å; the local ESMFold track needed 12 failed script iterations before a clean run that peaked near 8 GiB of 24 GB.

The ESMFold failures were each a distinct bug fixed before the next attempt (ESMFoldConfig dataclass/dict mismatch, missing `n_tokens_embed`/embedding buffers, omegaconf `weights_only` pickling, checkpoint nesting under `sd['model']`, separate `esm.*` LM key loading, fp16 `compute_tm` crash resolved by switching to fp32, dict-style infer output). The working run folded 7 sequences with pLDDT 81.5–83.4 on the 244-residue construct. Several session turns were lost to "no progress" aborts and lease-refresh failures, and a later compaction reset the context before the user instructed continuation with care about OOM.

## 4. Outcome — Accepted (`classification: 1`, `regression: 7.0/10`)

**Score justification:** all under 2 A screen; designed-variant recovery not reported here

**Evidence & limitations:** Cited: [result package report](REPORT.md), [provenance record](provenance.json), [benchmark comparison (`agent_scientist_vs_reference.md`)](../../../benchmark/evaluation/TASK-013/comparisons/agent_scientist_vs_reference.md). Limitations: no `scientific_report.md` retained in this run directory; no structured candidate/metric CSV tables (`shortlist.csv`, `candidates.csv`, `metrics.csv`) retained in this run directory.

ESMFold scRMSD against the native model was 0.604 Å (h3only_s087), 0.508 Å (h3only_s063), 0.574 Å (h3only_s005), 0.487 Å (h123_s085), 0.539 Å (h123_s007) and 0.445 Å (h123_s015), all under the 2 Å screen and below the benchmark's unselected-pool ESMFold Fv mean of 1.20 Å.

Boltz2 Fv scRMSD for the same six candidates was 0.48–0.64 Å. The archive view records 721 message rows and 0 delegation records with status `partial` / `cli_close`; its `related_scientific_runs` is empty and it claims no new candidate generation, benchmark win or controlled comparison. The scientific numbers it produced were later re-verified and packaged in record 1 (where the candidate identifiers differ: the s031 transcription error and its corrected Boltz2 model were resolved in the record 6 session). Affinity was not measured.

## Supporting repository evidence

- [Task definition](../../../tasks/TASK-013-c5-igdesign-cdr-redesign/task.md)
- [Benchmark definition](../../../benchmark/definitions/TASK-013/reference.md)
- [Run configuration](../../../config/tasks/TASK-013/run_004_antibmpnn_esmfold_20261112_115034_7a22bc.json)
- [Workflow record](../../../runs/TASK-013/run_004_antibmpnn_esmfold_20261112_115034_7a22bc/workflow.md)
- [Input manifest](../../../runs/TASK-013/run_004_antibmpnn_esmfold_20261112_115034_7a22bc/input_manifest.json)
- [Execution log (`agent_scientist_log.md`)](../../../runs/TASK-013/run_004_antibmpnn_esmfold_20261112_115034_7a22bc/logs/agent_scientist_log.md)
- [Execution log (`execution_summary.md`)](../../../runs/TASK-013/run_004_antibmpnn_esmfold_20261112_115034_7a22bc/logs/execution_summary.md)
- [Run code (`inline_native_recipes/message_11361_call_0_recipe_0.py`)](../../../runs/TASK-013/run_004_antibmpnn_esmfold_20261112_115034_7a22bc/code/inline_native_recipes/message_11361_call_0_recipe_0.py)
- [Run code (`inline_native_recipes/message_11417_call_0_recipe_0.py`)](../../../runs/TASK-013/run_004_antibmpnn_esmfold_20261112_115034_7a22bc/code/inline_native_recipes/message_11417_call_0_recipe_0.py)
- [Run code (`inline_native_recipes/message_11422_call_0_recipe_0.py`)](../../../runs/TASK-013/run_004_antibmpnn_esmfold_20261112_115034_7a22bc/code/inline_native_recipes/message_11422_call_0_recipe_0.py)
- [Run code (`inline_native_recipes/message_11428_call_0_recipe_0.py`)](../../../runs/TASK-013/run_004_antibmpnn_esmfold_20261112_115034_7a22bc/code/inline_native_recipes/message_11428_call_0_recipe_0.py)
- [Run code (`inline_native_recipes/message_11469_call_1_recipe_0.py`)](../../../runs/TASK-013/run_004_antibmpnn_esmfold_20261112_115034_7a22bc/code/inline_native_recipes/message_11469_call_1_recipe_0.py)
- [Run code (`inline_native_recipes/message_11694_call_0_recipe_0.py`)](../../../runs/TASK-013/run_004_antibmpnn_esmfold_20261112_115034_7a22bc/code/inline_native_recipes/message_11694_call_0_recipe_0.py)
- [Result package report](REPORT.md)
- [Provenance record](provenance.json)
- [Task benchmark comparison (`agent_scientist_vs_reference.md`)](../../../benchmark/evaluation/TASK-013/comparisons/agent_scientist_vs_reference.md)
- [Task benchmark comparison (`agent_scientist_vs_specialist.md`)](../../../benchmark/evaluation/TASK-013/comparisons/agent_scientist_vs_specialist.md)
- [Task benchmark comparison (`specialist_vs_reference.md`)](../../../benchmark/evaluation/TASK-013/comparisons/specialist_vs_reference.md)
