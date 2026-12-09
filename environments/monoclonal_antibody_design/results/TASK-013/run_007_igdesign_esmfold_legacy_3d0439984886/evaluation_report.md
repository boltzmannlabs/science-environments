# Evaluation report — TASK-013 / run_007_igdesign_esmfold_legacy_3d0439984886

- **Task ID:** `TASK-013` (`task_013_c5_igdesign_cdr_redesign`)
- **Run ID:** `run_007_igdesign_esmfold_legacy_3d0439984886`
- **Machine-readable record:** [`evaluation.json`](evaluation.json)
- **Evaluation method:** `AI` (rubric-grounded AI scoring from archived repository evidence)
- **Evaluator:** `Nagajyothi12345`
- **Evaluation status:** `completed` — means all four stages were assessed from available repository evidence (no `null` stage scores), **even when the underlying scientific execution was `partial` or failed**. It does **not** imply that the underlying scientific run completed successfully.
- **Underlying run execution status:** `completed` (from [`provenance.json`](provenance.json); record kind: `scientific_execution_archive`)

## Score summary

| Stage | Classification | Label | Regression (0–10) | Score justification |
|---|---:|---|---:|---|
| `hypothesis_generation` | 1 | Valid | 8.5 | released CSV rows served as the published comparator |
| `workflow_planning` | 1 | Correct | 9.0 | seeds frozen before generation; pilot verified loader; GPU gates |
| `workflow_execution` | 1 | Successful | 9.0 | receipts recorded; ledger rebuilt over unchanged evidence with backup |
| `outcome` | 1 | Accepted | 7.5 | pool maximum exceeded released maximum but 1-shot did not |

## Run context

**Record 2**  Original specialist scientific bundle · specialist.
**Chat-to-result support**  Yes · record 4.

## 1. Hypothesis generation — Valid (`classification: 1`, `regression: 8.5/10`)

**Score justification:** released CSV rows served as the published comparator

**Evidence & limitations:** Cited: [task definition](../../../tasks/TASK-013-c5-igdesign-cdr-redesign/task.md), [benchmark definition](../../../benchmark/definitions/TASK-013/reference.md), [workflow record](../../../runs/TASK-013/run_007_igdesign_esmfold_legacy_3d0439984886/workflow.md), [execution log (`agent_scientist_log.md`)](../../../runs/TASK-013/run_007_igdesign_esmfold_legacy_3d0439984886/logs/agent_scientist_log.md), [scientific report](scientific_report.md). Limitations: All primary stage artifacts are present in the repository.

Reference-backbone-conditioned IgDesign redesign of the Eculizumab heavy chain against the exact supplied human C5 construct would produce paired VH/VL outputs whose masked native recovery exceeds the released inverse-folding rows and whose ESMFold geometry stays close to the native model.

The prepared complex was 5I5K H/L/B with VH 122 aa and VL 107 aa; the VL was conditioned and never predicted, and all framework residues were preserved. Edit masks were HCDR1 VH 26–33, HCDR2 VH 51–58 and HCDR3 VH 97–111 (ANARCI 0-based domain indices mapped to 1-based VH positions), run as two separately labelled scopes, HCDR3-only and HCDR123. The antigen was a 200-residue crop of chain B closest to the Fv. Input hashes (PDB `4544039c…`, CSV `787d4406…`, masks `1c743f3a…`, crop `63d299e8…`) and the task, benchmark and ENVIRONMENT_SPEC pins were verified unchanged before execution, and the released CSV rows (HCDR3-only IF mean HCDR3 AAR 0.4828 over 62, HCDR123 IF 0.4776 over 67) served as the published comparator.

## 2. Workflow planning — Correct (`classification: 1`, `regression: 9.0/10`)

**Score justification:** seeds frozen before generation; pilot verified loader; GPU gates

**Evidence & limitations:** Cited: [run configuration](../../../config/tasks/TASK-013/run_007_igdesign_esmfold_legacy_3d0439984886.json), [workflow record](../../../runs/TASK-013/run_007_igdesign_esmfold_legacy_3d0439984886/workflow.md), [input manifest](../../../runs/TASK-013/run_007_igdesign_esmfold_legacy_3d0439984886/input_manifest.json), [run code (`build_bundle.py`)](../../../runs/TASK-013/run_007_igdesign_esmfold_legacy_3d0439984886/code/build_bundle.py), [execution log (`agent_scientist_log.md`)](../../../runs/TASK-013/run_007_igdesign_esmfold_legacy_3d0439984886/logs/agent_scientist_log.md). Limitations: All primary stage artifacts are present in the repository.

Research through the saved hierarchy, then a frozen stage manifest for IgDesign sampling in four separate budgets, followed by a matched ESMFold panel and a hierarchical result review.

Research ran as `antibody-specialist-v2 → monoclonal-research-coordinator → 5 named workers` and returned 50 findings, disposed 45 incorporated, 3 conflict_resolved and 2 inapplicable. Generation used IgDesign local fp16 (memory-safe wrapper on the RTX 3090, checkpoints `igdesign_acvr2b_holdout.ckpt` + `igmpnn_acvr2b_holdout.ckpt`) with frozen sampling: 1-shot (1×1×1) and a 100-sample pool (10×10×1) for each scope, seeds 1/13/17/29 frozen before generation, 202 samples in total under the shared GPU lock with a 2 GiB reserve. A one-sample pilot verified the loader and crop first. Recovery used the frozen position-aligned AAR convention with 1-shot and best-of-100 reported separately; structural consistency used local ESMFold with identical settings for native and four candidates, one Kabsch fit on VH non-CDR plus all VL Cα atoms, and per-CDR/Fv RMSD against the same-predictor native model.

## 3. Workflow execution — Successful (`classification: 1`, `regression: 9.0/10`)

**Score justification:** receipts recorded; ledger rebuilt over unchanged evidence with backup

**Evidence & limitations:** Cited: [provenance record](provenance.json), [execution log (`agent_scientist_log.md`)](../../../runs/TASK-013/run_007_igdesign_esmfold_legacy_3d0439984886/logs/agent_scientist_log.md), [execution log (`esmfold_panel.log`)](../../../runs/TASK-013/run_007_igdesign_esmfold_legacy_3d0439984886/logs/esmfold_panel.log), [run code (`build_bundle.py`)](../../../runs/TASK-013/run_007_igdesign_esmfold_legacy_3d0439984886/code/build_bundle.py), [result package report](REPORT.md). Limitations: All primary stage artifacts are present in the repository.

Pilot plus four accepted IgDesign executions produced 202 samples with exit 0; two launches were deferred at ≥90% GPU use and no job was resubmitted; the ESMFold panel folded native plus four distinct candidates with a native self-check of 0.000 Å.

Generation receipts recorded per-config output hashes (hcdr3_1shot 44.5 s, rows 1; the three pool configs 100 rows each). Selection took the top joint AAR within scope with a distinct HCDR3 and a passed protected-region check: ig123_s084 (joint 0.7419), ig123_s005 (0.6774), ig3_s082 (0.6667) and ig3_s096 (0.6667), all with VL identical and framework protected. ESMFold models were scored against the native model; ig123_s005 showed an HCDR2 deviation of 1.875 Å and was retained as a genuine negative rather than dropped. The final review leaf `sa-0-9ea5ffc5` returned `accept_with_notes` with two documentation-only warnings (comparison.md visibility for the reviewer, two pLDDT averaging scopes), closed in `review_disposition_addendum.md`. A documentation-only hash mismatch forced a versioned ledger rebuild over unchanged evidence, with the prior ledger backed up under `ledger_backups/20261128T061500Z`.

## 4. Outcome — Accepted (`classification: 1`, `regression: 7.5/10`)

**Score justification:** pool maximum exceeded released maximum but 1-shot did not

**Evidence & limitations:** Cited: [result package report](REPORT.md), [scientific report](scientific_report.md), [provenance record](provenance.json), [shortlist](shortlist.csv), [benchmark comparison](benchmark_comparison.csv), [archived run metadata](run.json), [benchmark comparison (`agent_scientist_vs_reference.md`)](../../../benchmark/evaluation/TASK-013/comparisons/agent_scientist_vs_reference.md). Limitations: All primary stage artifacts are present in the repository.

HCDR3-only 1-shot AAR was 0.4667 and the 100-pool reached mean 0.5073 and max 0.6667; HCDR123 pool joint recovery peaked at 0.7419 (ig123_s084) with per-CDR maxima 0.7500/0.8750/0.7333 that do not co-occur in one sequence.

No full native recovery occurred in any pool, and all 202 designed CDRs kept the native length. ESMFold Fv scRMSD for the shortlist was 0.263 Å (ig123_s084, pLDDT 87.99), 0.500 Å (ig123_s005), 0.386 Å (ig3_s082) and 0.459 Å (ig3_s096), against a native self-check of 0.000 Å. Compared with the released IF rows (HCDR3-only mean 0.4828/max 0.5333; HCDR123 HCDR3 0.4776/0.5333), the 100-pool maximum of 0.6667 exceeded the released maximum but the 1-shot did not. Published ABB2/ABB3/ABB3-LM/ESMFold values were kept source-reported and separate; no binding or function claim was made. Status `completed`; scientific state `completed_with_reported_limitations` once packaged in record 4.

## Supporting repository evidence

- [Task definition](../../../tasks/TASK-013-c5-igdesign-cdr-redesign/task.md)
- [Benchmark definition](../../../benchmark/definitions/TASK-013/reference.md)
- [Run configuration](../../../config/tasks/TASK-013/run_007_igdesign_esmfold_legacy_3d0439984886.json)
- [Workflow record](../../../runs/TASK-013/run_007_igdesign_esmfold_legacy_3d0439984886/workflow.md)
- [Input manifest](../../../runs/TASK-013/run_007_igdesign_esmfold_legacy_3d0439984886/input_manifest.json)
- [Execution log (`agent_scientist_log.md`)](../../../runs/TASK-013/run_007_igdesign_esmfold_legacy_3d0439984886/logs/agent_scientist_log.md)
- [Execution log (`esmfold_panel.log`)](../../../runs/TASK-013/run_007_igdesign_esmfold_legacy_3d0439984886/logs/esmfold_panel.log)
- [Execution log (`esmfold_smoke.log`)](../../../runs/TASK-013/run_007_igdesign_esmfold_legacy_3d0439984886/logs/esmfold_smoke.log)
- [Execution log (`esmfold_smoke2.log`)](../../../runs/TASK-013/run_007_igdesign_esmfold_legacy_3d0439984886/logs/esmfold_smoke2.log)
- [Execution log (`execution_summary.md`)](../../../runs/TASK-013/run_007_igdesign_esmfold_legacy_3d0439984886/logs/execution_summary.md)
- [Execution log (`hcdr123_1shot.log`)](../../../runs/TASK-013/run_007_igdesign_esmfold_legacy_3d0439984886/logs/hcdr123_1shot.log)
- [Execution log (`hcdr123_pool.log`)](../../../runs/TASK-013/run_007_igdesign_esmfold_legacy_3d0439984886/logs/hcdr123_pool.log)
- [Execution log (`hcdr3_1shot.log`)](../../../runs/TASK-013/run_007_igdesign_esmfold_legacy_3d0439984886/logs/hcdr3_1shot.log)
- [Execution log (`hcdr3_pool.log`)](../../../runs/TASK-013/run_007_igdesign_esmfold_legacy_3d0439984886/logs/hcdr3_pool.log)
- [Execution log (`pilot_hcdr3.log`)](../../../runs/TASK-013/run_007_igdesign_esmfold_legacy_3d0439984886/logs/pilot_hcdr3.log)
- [Run code (`build_bundle.py`)](../../../runs/TASK-013/run_007_igdesign_esmfold_legacy_3d0439984886/code/build_bundle.py)
- [Run code (`eval_scrmsd.py`)](../../../runs/TASK-013/run_007_igdesign_esmfold_legacy_3d0439984886/code/eval_scrmsd.py)
- [Run code (`extract_reference_domains.py`)](../../../runs/TASK-013/run_007_igdesign_esmfold_legacy_3d0439984886/code/extract_reference_domains.py)
- [Run code (`predict_esmfold.py`)](../../../runs/TASK-013/run_007_igdesign_esmfold_legacy_3d0439984886/code/predict_esmfold.py)
- [Run code (`run_igdesign_task13.py`)](../../../runs/TASK-013/run_007_igdesign_esmfold_legacy_3d0439984886/code/run_igdesign_task13.py)
- [Run code (`score_aar.py`)](../../../runs/TASK-013/run_007_igdesign_esmfold_legacy_3d0439984886/code/score_aar.py)
- [Result package report](REPORT.md)
- [Scientific report](scientific_report.md)
- [Provenance record](provenance.json)
- [Shortlist](shortlist.csv)
- [Benchmark comparison](benchmark_comparison.csv)
- [Archived run metadata](run.json)
- [Task benchmark comparison (`agent_scientist_vs_reference.md`)](../../../benchmark/evaluation/TASK-013/comparisons/agent_scientist_vs_reference.md)
- [Task benchmark comparison (`agent_scientist_vs_specialist.md`)](../../../benchmark/evaluation/TASK-013/comparisons/agent_scientist_vs_specialist.md)
- [Task benchmark comparison (`specialist_vs_reference.md`)](../../../benchmark/evaluation/TASK-013/comparisons/specialist_vs_reference.md)
