# Evaluation report — TASK-011 / run_003_abb2_20261124_111938_b27932

- **Task ID:** `TASK-011` (`task_011_il17a_igdesign_cdr_redesign`)
- **Run ID:** `run_003_abb2_20261124_111938_b27932`
- **Machine-readable record:** [`evaluation.json`](evaluation.json)
- **Evaluation method:** `AI` (rubric-grounded AI scoring from archived repository evidence)
- **Evaluator:** `Nagajyothi12345`
- **Evaluation status:** `completed` — means all four stages were assessed from available repository evidence (no `null` stage scores), **even when the underlying scientific execution was `partial` or failed**. It does **not** imply that the underlying scientific run completed successfully.
- **Underlying run execution status:** `partial` (from [`provenance.json`](provenance.json); record kind: `native_chat_archive`)

## Score summary

| Stage | Classification | Label | Regression (0–10) | Score justification |
|---|---:|---|---:|---|
| `hypothesis_generation` | 1 | Valid | 8.0 | one resumed session carries Task 11 through identity recovery |
| `workflow_planning` | 1 | Correct | 8.0 | recovery arms with reuse-by-hash and stop-any-arm rule |
| `workflow_execution` | 1 | Successful | 8.0 | continuation interruptions; identity gate, reconciliation and review completed |
| `outcome` | 1 | Accepted | 7.0 | archive partial; scientific status deferred to original records |

## Run context

**Record 3**  Native chat archive of the session that produced records 1 and 2 · specialist.
**Verified session**  `task11_subagent` · `20261124_111938_b27932`.
**Chat-to-result support**  Yes · record 2.

## 1. Hypothesis generation — Valid (`classification: 1`, `regression: 8.0/10`)

**Score justification:** one resumed session carries Task 11 through identity recovery

**Evidence & limitations:** Cited: [task definition](../../../tasks/TASK-011-il17a-igdesign-cdr-redesign/task.md), [benchmark definition](../../../benchmark/definitions/TASK-011/reference.md), [workflow record](../../../runs/TASK-011/run_003_abb2_20261124_111938_b27932/workflow.md), [execution log (`agent_scientist_log.md`)](../../../runs/TASK-011/run_003_abb2_20261124_111938_b27932/logs/agent_scientist_log.md), [result package report](REPORT.md). Limitations: All primary stage artifacts are present in the repository.

One specialist session, resumed across continuation prompts, would carry Task 11 from input verification through CDR generation to a benchmark recovery that resolved the IL-17A/IL-17F identity conflict.

The native chat (1,585 message rows, 28 saved-specialist delegation records, `cli_close` after about 43 hours) opened with the user's instruction to run Task 11 end to end through `antibody-specialist-v2` with parallel workflows, benchmark against the task's benchmark folder, and coordinate heavy local GPU and RAM stages through the shared `shared_gpu_stage.lock` and `shared_ram_stage.lock`. The scientific premise the session worked from was that reference-backbone-conditioned heavy-chain CDR redesign of Afasevikumab, keeping the framework and paired VL and labelling the HCDR3-only and HCDR123 scopes separately, could be benchmarked against the released CSV positive control. The control was the unmodified 6PPG Fv carried through every evaluation lane.

## 2. Workflow planning — Correct (`classification: 1`, `regression: 8.0/10`)

**Score justification:** recovery arms with reuse-by-hash and stop-any-arm rule

**Evidence & limitations:** Cited: [run configuration](../../../config/tasks/TASK-011/run_003_abb2_20261124_111938_b27932.json), [workflow record](../../../runs/TASK-011/run_003_abb2_20261124_111938_b27932/workflow.md), [input manifest](../../../runs/TASK-011/run_003_abb2_20261124_111938_b27932/input_manifest.json), [run code (`code/analyze_boltz2.py`)](../../../runs/TASK-011/run_003_abb2_20261124_111938_b27932/code/code/analyze_boltz2.py), [execution log (`agent_scientist_log.md`)](../../../runs/TASK-011/run_003_abb2_20261124_111938_b27932/logs/agent_scientist_log.md). Limitations: All primary stage artifacts are present in the repository.

MAIN executed the scientific tools while the saved hierarchy returned research, tool-scout, workflow and review handoffs; a later recovery added an identity gate, a matched-predictor lane and a fail-closed target blocker.

The session's first plan (imported 14:4xZ on Nov 24) ran IgDesign masked reconstruction and AntiBMPNN fixed-backbone redesign on the two CDR masks with Boltz2 antigen-free Fv evaluation of a 12-plus-native panel, after the complex `complex_hlf_6ppg.pdb` (VH 1–123, VL 1–108, F 109 residues) and `masks.json` were prepared with sequence assertions. The hierarchy was `antibody-specialist-v2` → `monoclonal-research-coordinator`; the first research dispatch failed on a provider rate limit and the review dispatch on an empty conversation snapshot. On Nov 26 the same chat received a recovery assignment with a fresh ledger at `benchmark_recovery_20261126T050919Z`: WF-A1 scope erratum, WF-B1 ABodyBuilder2 matched scRMSD, WF-C1 predicted IL-17A complex (owner authorization required) and WF-D1 exact experimental IL-17A arm, with instructions to reuse valid artifacts by hash, keep source-reported values separate from executed ones, and stop any arm whose exact input could not be resolved.

## 3. Workflow execution — Successful (`classification: 1`, `regression: 8.0/10`)

**Score justification:** continuation interruptions; identity gate, reconciliation and review completed

**Evidence & limitations:** Cited: [provenance record](provenance.json), [execution log (`agent_scientist_log.md`)](../../../runs/TASK-011/run_003_abb2_20261124_111938_b27932/logs/agent_scientist_log.md), [execution log (`execution_summary.md`)](../../../runs/TASK-011/run_003_abb2_20261124_111938_b27932/logs/execution_summary.md), [run code (`code/analyze_boltz2.py`)](../../../runs/TASK-011/run_003_abb2_20261124_111938_b27932/code/code/analyze_boltz2.py), [result package report](REPORT.md). Limitations: underlying run `execution_status` is `partial` in `provenance.json`.

Generation and Boltz2 scoring on Nov 24, then the Nov 26 identity gate, RCSB reconciliation with HTTP controls, the ABodyBuilder2 control run and an independent post-validation review.

On Nov 24 the chat produced 202 IgDesign samples, 80 AntiBMPNN sequences (`6b05a35d…`, `6b05a36d…`) and 13 Boltz2 models, excluding four submissions on payload or service defects and correcting the transposed Kabsch rotation after the native-control check. Many continuation prompts between Nov 24 and 26 returned "Your request was not processed" or were interrupted. On Nov 26 the identity gate (`sa-0-70f2a3f5`) established the assay-label finding and the 6PPG/IL-17F identity, reconciliation v2 (`sa-0-f4cf36ae`) converted two rate-limited RCSB queries into confirmed negatives with positive and negative HTTP controls, and MAIN ran ABodyBuilder2 on the native VH/VL after fixing an IMGT insertion-code lookup and an inverted Kabsch rotation. The post-validation review (`sa-0-a551aa3a`, `accept_with_notes`) verified the nine frozen artifacts by SHA-256 and flagged only that the IL-17A objective remains blocked. The archive retains the recovery research returns, the 41-row and v2/v3 `benchmark_comparison.csv` files, the evidence snapshots and `remote_jobs.json`.

## 4. Outcome — Accepted (`classification: 1`, `regression: 7.0/10`)

**Score justification:** archive partial; scientific status deferred to original records

**Evidence & limitations:** Cited: [result package report](REPORT.md), [provenance record](provenance.json), [benchmark comparison (`specialist_vs_reference.md`)](../../../benchmark/evaluation/TASK-011/comparisons/specialist_vs_reference.md). Limitations: no `scientific_report.md` retained in this run directory; no structured candidate/metric CSV tables (`shortlist.csv`, `candidates.csv`, `metrics.csv`) retained in this run directory.

A validated antigen-free ABB2 native control at Fv 0.6553 Å and the relabelled IL-17F-conditioned results were all that remained with the exact IL-17A objective blocked.

Its Nov 24 closeout listed the IgDesign recovery figures (HCDR3-only 0.5000/0.6875, HCDR123 0.75/0.75/0.4375 one-shot and 0.875/1.000/0.6875 best-of-100), the 80 AntiBMPNN sequences, the 13 Boltz2 models and the 41-row benchmark comparison, and its later turns recorded that the IL-17A arm could not proceed without an experimental IL-17A + Afasevikumab complex. The archive points to record 2 as the existing scientific result and claims no new candidate generation, benchmark win or controlled base-versus-specialist comparison. `reused_artifact_scopes.json` labels the reused designs IL-17F-conditioned and antigen-free, and `context_only_values_v1.json` keeps the released ABB2/ABB3/ABB3-LM/ESMFold values separate with the rule not to pool, average or select a favorable predictor. The archive status is `partial` with scientific status deferred to the original records.


**Table key.** 1 means the stage fully meets the task requirements. 0 means some requirement is unmet or unverified. The score table shows partial credit.

## Supporting repository evidence

- [Task definition](../../../tasks/TASK-011-il17a-igdesign-cdr-redesign/task.md)
- [Benchmark definition](../../../benchmark/definitions/TASK-011/reference.md)
- [Run configuration](../../../config/tasks/TASK-011/run_003_abb2_20261124_111938_b27932.json)
- [Workflow record](../../../runs/TASK-011/run_003_abb2_20261124_111938_b27932/workflow.md)
- [Input manifest](../../../runs/TASK-011/run_003_abb2_20261124_111938_b27932/input_manifest.json)
- [Execution log (`agent_scientist_log.md`)](../../../runs/TASK-011/run_003_abb2_20261124_111938_b27932/logs/agent_scientist_log.md)
- [Execution log (`execution_summary.md`)](../../../runs/TASK-011/run_003_abb2_20261124_111938_b27932/logs/execution_summary.md)
- [Run code (`code/analyze_boltz2.py`)](../../../runs/TASK-011/run_003_abb2_20261124_111938_b27932/code/code/analyze_boltz2.py)
- [Run code (`code/run_igdesign.py`)](../../../runs/TASK-011/run_003_abb2_20261124_111938_b27932/code/code/run_igdesign.py)
- [Run code (`inline_native_recipes/message_46240_call_1_recipe_0.py`)](../../../runs/TASK-011/run_003_abb2_20261124_111938_b27932/code/inline_native_recipes/message_46240_call_1_recipe_0.py)
- [Run code (`inline_native_recipes/message_46265_call_1_recipe_0.py`)](../../../runs/TASK-011/run_003_abb2_20261124_111938_b27932/code/inline_native_recipes/message_46265_call_1_recipe_0.py)
- [Run code (`inline_native_recipes/message_46389_call_0_recipe_0.py`)](../../../runs/TASK-011/run_003_abb2_20261124_111938_b27932/code/inline_native_recipes/message_46389_call_0_recipe_0.py)
- [Run code (`inline_native_recipes/message_46918_call_0_recipe_0.py`)](../../../runs/TASK-011/run_003_abb2_20261124_111938_b27932/code/inline_native_recipes/message_46918_call_0_recipe_0.py)
- [Result package report](REPORT.md)
- [Provenance record](provenance.json)
- [Task benchmark comparison (`specialist_vs_reference.md`)](../../../benchmark/evaluation/TASK-011/comparisons/specialist_vs_reference.md)
