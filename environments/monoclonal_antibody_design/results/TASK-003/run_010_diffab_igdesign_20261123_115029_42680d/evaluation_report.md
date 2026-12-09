# Evaluation report — TASK-003 / run_010_diffab_igdesign_20261123_115029_42680d

- **Task ID:** `TASK-003` (`task_003_pd1_framework_guided_cdr_design`)
- **Run ID:** `run_010_diffab_igdesign_20261123_115029_42680d`
- **Machine-readable record:** [`evaluation.json`](evaluation.json)
- **Evaluation method:** `AI` (rubric-grounded AI scoring from archived repository evidence)
- **Evaluator:** `Nagajyothi12345`
- **Evaluation status:** `completed` — means all four stages were assessed from available repository evidence (no `null` stage scores), **even when the underlying scientific execution was `partial` or failed**. It does **not** imply that the underlying scientific run completed successfully.
- **Underlying run execution status:** `partial` (from [`provenance.json`](provenance.json); record kind: `native_chat_archive`)

## Score summary

| Stage | Classification | Label | Regression (0–10) | Score justification |
|---|---:|---|---:|---|
| `hypothesis_generation` | 1 | Valid | 9.0 | Pre-registered shortlist hypothesis with matched comparators, review survival |
| `workflow_planning` | 1 | Correct | 9.0 | Eleven-stage hashed ledger, frozen selection, named review hierarchy |
| `workflow_execution` | 1 | Successful | 8.5 | All stages ran; review resolved; blocker repaired, original preserved |
| `outcome` | 1 | Accepted | 8.5 | Check-complete true, hashes byte-identical; limitations fully enumerated |

## Run context

**Record 10**  Linked chat for records 4 and 5 · specialist.
**Verified session**  `task3_subagent` · `20261123_115029_42680d`.
**Chat-to-result support**  Yes · record 5.

## 1. Hypothesis generation — Valid (`classification: 1`, `regression: 9.0/10`)

**Score justification:** Pre-registered shortlist hypothesis with matched comparators, review survival

**Evidence & limitations:** Cited: [task definition](../../../tasks/TASK-003-pd1-framework-guided-cdr-design/task.md), [benchmark definition](../../../benchmark/definitions/TASK-003/reference.md), [workflow record](../../../runs/TASK-003/run_010_diffab_igdesign_20261123_115029_42680d/workflow.md), [execution log (`agent_scientist_log.md`)](../../../runs/TASK-003/run_010_diffab_igdesign_20261123_115029_42680d/logs/agent_scientist_log.md), [result package report](REPORT.md). Limitations: All primary stage artifacts are present in the repository.

The specialist campaign asked whether a two-arm DiffAb versus IgDesign comparison on the frozen PD-1 framework could deliver a pre-registered shortlist above the matched comparators and survive an independent result review.

The campaign's hypothesis matched run_004: that DiffAb codesign_multicdrs (seed 20261123) and IgDesign ESM-2 3B LMDesign (seeds 2000-2031), run on the byte-frozen IGHV3-23*01/IGKV1-5*01 framework and stage-0 PD-1 pose, would differ in Protenix ipTM and 26-residue 4ZQK footprint overlap, with candidates exceeding the matched H965 and D12 comparators. The antigen was PD-1 ECD Q15116 mature 25-150 with UniProt-canonical C93; the deliverable was the pd1_results bundle (designed sequences, metrics, shortlist, benchmark comparison, report) plus the environment package with benchmark comparison.md and figures.

## 2. Workflow planning — Correct (`classification: 1`, `regression: 9.0/10`)

**Score justification:** Eleven-stage hashed ledger, frozen selection, named review hierarchy

**Evidence & limitations:** Cited: [run configuration](../../../config/tasks/TASK-003/run_010_diffab_igdesign_20261123_115029_42680d.json), [workflow record](../../../runs/TASK-003/run_010_diffab_igdesign_20261123_115029_42680d/workflow.md), [input manifest](../../../runs/TASK-003/run_010_diffab_igdesign_20261123_115029_42680d/input_manifest.json), [run code (`inline_native_recipes/message_42760_call_0_recipe_0.py`)](../../../runs/TASK-003/run_010_diffab_igdesign_20261123_115029_42680d/code/inline_native_recipes/message_42760_call_0_recipe_0.py), [execution log (`agent_scientist_log.md`)](../../../runs/TASK-003/run_010_diffab_igdesign_20261123_115029_42680d/logs/agent_scientist_log.md). Limitations: All primary stage artifacts are present in the repository.

MAIN ran an eleven-stage ledger with a frozen pre-registered selection, a named research and result-review hierarchy, and a Boltz-2 concordance check that was never averaged with Protenix.

The stage plan (plan_sha256 c3066caa) had 11 active stages: stage-0 verification, DiffAb arm, IgDesign arm, sequence/framework gates E01-E04, Protenix screening (seed 101 x 5), interface metrics, pre-registered deterministic selection frozen 2026-11-23T18:54:26Z (strict cap 4 per arm), Protenix refinement (seeds 101/102/103 x 5), Boltz-2 concordance (seed 37, 1 sample), metrics and bundle, and environment packaging. The research and final result review ran through the named hierarchy sa-0-5d45d2fb to sa-0-bcd232b4 to leaf sa-0-0a38959b, with 27 findings dispositioned. MAIN frozen task identity, back-filled receipts for direct launches, and the S1 invalidate-to-v2 chain after the frozen E5 collector annotated the shortlist were recorded as process disclosures.

## 3. Workflow execution — Successful (`classification: 1`, `regression: 8.5/10`)

**Score justification:** All stages ran; review resolved; blocker repaired, original preserved

**Evidence & limitations:** Cited: [provenance record](provenance.json), [execution log (`agent_scientist_log.md`)](../../../runs/TASK-003/run_010_diffab_igdesign_20261123_115029_42680d/logs/agent_scientist_log.md), [execution log (`execution_summary.md`)](../../../runs/TASK-003/run_010_diffab_igdesign_20261123_115029_42680d/logs/execution_summary.md), [run code (`inline_native_recipes/message_42760_call_0_recipe_0.py`)](../../../runs/TASK-003/run_010_diffab_igdesign_20261123_115029_42680d/code/inline_native_recipes/message_42760_call_0_recipe_0.py), [result package report](REPORT.md). Limitations: underlying run `execution_status` is `partial` in `provenance.json`.

Both arms completed (62 unique, 55 gate-pass), evaluation covered 48 records with refinement 10/10 x 15 poses, the review returned accept_with_notes, and a runtime repair closed the check-complete gate.

DiffAb gave 32 unique and IgDesign 30 unique candidates with framework byte-exact on 64/64 records; 7 DiffAb N-glycosylation designs failed the hard gate and were retained as valid negatives. The 48-record evaluation ran Protenix screening and refinement (10 shortlisted x 15 poses, 7/8 above H965 best-of-15 with w3_diffab_010 at 0.6500 below, corrected per review) and Boltz-2 12/12. The independent review returned accept_with_notes with all 27 findings resolved and results_sha256 0d8eb951. The ledger's check-complete initially failed only on an init-time pd1_results directory literal in the frozen task identity, recorded in COMPLETION_BLOCKER.md (sha 783f80af) and adjudicated by the review as a formal defect; a runtime repair (task3-folder-validation-fix-proof.json) closed the folder-deliverable gate without altering any frozen identity or scientific result, and COMPLETION_BLOCKER.md received a dated SUPERSEDED header with the original preserved.

## 4. Outcome — Accepted (`classification: 1`, `regression: 8.5/10`)

**Score justification:** Check-complete true, hashes byte-identical; limitations fully enumerated

**Evidence & limitations:** Cited: [result package report](REPORT.md), [provenance record](provenance.json), [benchmark comparison (`agent_scientist_vs_reference.md`)](../../../benchmark/evaluation/TASK-003/comparisons/agent_scientist_vs_reference.md). Limitations: no `scientific_report.md` retained in this run directory; no structured candidate/metric CSV tables (`shortlist.csv`, `candidates.csv`, `metrics.csv`) retained in this run directory.

The campaign delivered the run_004 result: IgDesign median ipTM 0.7046 vs DiffAb 0.6357, 33/46 candidates above H965 0.6501, an 8-member strict-cap shortlist led by W2_006 at 0.8221, and discordant Boltz-2 concordance.

The scientific result was IgDesign 0.7046 vs DiffAb 0.6357 median screening ipTM, 33/46 candidates above the matched H965 (0.6501) and 43/46 above D12 (0.6154), W2_006 at 0.8221 as shortlist leader, and Boltz-2 global sign agreement 12/28 (0.43) and pair agreement 14/28 (0.50) with comparators reordered (H965 0.7502 below D12 0.8512). The ledger reached check-complete true with reasons empty and plan and results hashes byte-identical to the recorded review; 9 files sat in pd1_results and 14 in the environment results package, runs 001 to 003 were untouched and no commits or pushes were made. Not established: affinity, PD-1/PD-L1 blockade or function, the published AUROC 0.76, EF1% 7.41, campaign AUC 0.95 and AAR 0.317 (source_reported, counterparts not_evaluated), a fresh mask recomputation, and multi-seed screening scope.


**Table key.** 1 means the stage fully meets the task requirements. 0 means some requirement is unmet or unverified. The score table shows partial credit.

## Supporting repository evidence

- [Task definition](../../../tasks/TASK-003-pd1-framework-guided-cdr-design/task.md)
- [Benchmark definition](../../../benchmark/definitions/TASK-003/reference.md)
- [Run configuration](../../../config/tasks/TASK-003/run_010_diffab_igdesign_20261123_115029_42680d.json)
- [Workflow record](../../../runs/TASK-003/run_010_diffab_igdesign_20261123_115029_42680d/workflow.md)
- [Input manifest](../../../runs/TASK-003/run_010_diffab_igdesign_20261123_115029_42680d/input_manifest.json)
- [Execution log (`agent_scientist_log.md`)](../../../runs/TASK-003/run_010_diffab_igdesign_20261123_115029_42680d/logs/agent_scientist_log.md)
- [Execution log (`execution_summary.md`)](../../../runs/TASK-003/run_010_diffab_igdesign_20261123_115029_42680d/logs/execution_summary.md)
- [Run code (`inline_native_recipes/message_42760_call_0_recipe_0.py`)](../../../runs/TASK-003/run_010_diffab_igdesign_20261123_115029_42680d/code/inline_native_recipes/message_42760_call_0_recipe_0.py)
- [Run code (`inline_native_recipes/message_42762_call_0_recipe_0.py`)](../../../runs/TASK-003/run_010_diffab_igdesign_20261123_115029_42680d/code/inline_native_recipes/message_42762_call_0_recipe_0.py)
- [Run code (`inline_native_recipes/message_42766_call_0_recipe_0.py`)](../../../runs/TASK-003/run_010_diffab_igdesign_20261123_115029_42680d/code/inline_native_recipes/message_42766_call_0_recipe_0.py)
- [Run code (`inline_native_recipes/message_42768_call_0_recipe_0.py`)](../../../runs/TASK-003/run_010_diffab_igdesign_20261123_115029_42680d/code/inline_native_recipes/message_42768_call_0_recipe_0.py)
- [Run code (`inline_native_recipes/message_42770_call_0_recipe_0.py`)](../../../runs/TASK-003/run_010_diffab_igdesign_20261123_115029_42680d/code/inline_native_recipes/message_42770_call_0_recipe_0.py)
- [Run code (`inline_native_recipes/message_42775_call_0_recipe_0.py`)](../../../runs/TASK-003/run_010_diffab_igdesign_20261123_115029_42680d/code/inline_native_recipes/message_42775_call_0_recipe_0.py)
- [Result package report](REPORT.md)
- [Provenance record](provenance.json)
- [Task benchmark comparison (`agent_scientist_vs_reference.md`)](../../../benchmark/evaluation/TASK-003/comparisons/agent_scientist_vs_reference.md)
- [Task benchmark comparison (`agent_scientist_vs_specialist.md`)](../../../benchmark/evaluation/TASK-003/comparisons/agent_scientist_vs_specialist.md)
- [Task benchmark comparison (`specialist_vs_reference.md`)](../../../benchmark/evaluation/TASK-003/comparisons/specialist_vs_reference.md)
