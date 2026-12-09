# Evaluation report — TASK-016 / run_001_igdesign_esmfold_20261128_051959_29cc97

- **Task ID:** `TASK-016` (`task_016_tslp_igdesign_cdr_redesign`)
- **Run ID:** `run_001_igdesign_esmfold_20261128_051959_29cc97`
- **Machine-readable record:** [`evaluation.json`](evaluation.json)
- **Evaluation method:** `AI` (rubric-grounded AI scoring from archived repository evidence)
- **Evaluator:** `Nagajyothi12345`
- **Evaluation status:** `completed` — means all four stages were assessed from available repository evidence (no `null` stage scores), **even when the underlying scientific execution was `partial` or failed**. It does **not** imply that the underlying scientific run completed successfully.
- **Underlying run execution status:** `completed` (from [`provenance.json`](provenance.json); record kind: `scientific_execution_archive`)

## Score summary

| Stage | Classification | Label | Regression (0–10) | Score justification |
|---|---:|---|---:|---|
| `hypothesis_generation` | 1 | Valid | 9.0 | matched native control, within-predictor comparison, pre-set consistency criterion |
| `workflow_planning` | 1 | Correct | 9.0 | frozen stage manifest, sha256-pinned inputs, fixed ranking rules |
| `workflow_execution` | 1 | Successful | 8.0 | six blocked attempts, then full chain, 44 structures, zero errors |
| `outcome` | 1 | Accepted | 8.0 | gain predictor-specific; 'ABB2 whole-Fv did not support it'; no affinity |

## Run context

**Record 1**  Authoritative specialist result · specialist.
**Verified session**  `task16_subagent` · `20261128_051959_29cc97`.
**Chat-to-result support**  Yes · record 3.

## 1. Hypothesis generation — Valid (`classification: 1`, `regression: 9.0/10`)

**Score justification:** matched native control, within-predictor comparison, pre-set consistency criterion

**Evidence & limitations:** Cited: [task definition](../../../tasks/TASK-016-tslp-igdesign-cdr-redesign/task.md), [benchmark definition](../../../benchmark/definitions/TASK-016/reference.md), [workflow record](../../../runs/TASK-016/run_001_igdesign_esmfold_20261128_051959_29cc97/workflow.md), [execution log (`agent_scientist_log.md`)](../../../runs/TASK-016/run_001_igdesign_esmfold_20261128_051959_29cc97/logs/agent_scientist_log.md), [scientific report](scientific_report.md). Limitations: All primary stage artifacts are present in the repository.

Tezepelumab HCDR variants sampled by IgDesign on the 5J13 crystal Fv could fold, under four independent predictors, as close to the crystal geometry as the identically folded native control.

The specialist session (`antibody-specialist-v2` root `sa-0-3b7af454`-family lineage, original execution `run_001_subagent_20261128T051639Z`) tested whether masked native reconstruction of Tezepelumab heavy CDRs conditioned on the 5J13 tezepelumab–TSLP crystal would yield designed variants whose predictor-folded Fv is at least as geometrically consistent with the 5J13 crystal Fv as the native sequence itself. Two separately labelled edit scopes were declared, HCDR3-only (VH 0-based 96–110, 15 positions) and HCDR123 (25–32, 50–57, 96–110), with framework, whole VL and TSLP antigen protected, and the unmodified native was carried as the matched control under an identical protocol so that each candidate could be compared within predictor rather than across predictors.

## 2. Workflow planning — Correct (`classification: 1`, `regression: 9.0/10`)

**Score justification:** frozen stage manifest, sha256-pinned inputs, fixed ranking rules

**Evidence & limitations:** Cited: [run configuration](../../../config/tasks/TASK-016/run_001_igdesign_esmfold_20261128_051959_29cc97.json), [workflow record](../../../runs/TASK-016/run_001_igdesign_esmfold_20261128_051959_29cc97/workflow.md), [input manifest](../../../runs/TASK-016/run_001_igdesign_esmfold_20261128_051959_29cc97/input_manifest.json), [run code (`original/code/_tmp_igdesign.py`)](../../../runs/TASK-016/run_001_igdesign_esmfold_20261128_051959_29cc97/code/original/code/_tmp_igdesign.py), [execution log (`agent_scientist_log.md`)](../../../runs/TASK-016/run_001_igdesign_esmfold_20261128_051959_29cc97/logs/agent_scientist_log.md). Limitations: All primary stage artifacts are present in the repository.

A staged wfA_crystal_reference chain (S0 identity freeze → S1 IgDesign generation → S2 validity shortlist → S3 four-predictor Fv prediction → S4 scRMSD packaging) plus a wfB_self_reference diagnostic, each stage run through a task-owned `code/stage_driver.py` with sha256-pinned inputs.

The frozen stage manifest set IgDesign at pinned commit 70431eef with the ACVR2B-holdout LM and IgMPNN checkpoints, 10 decoding orders × 10 ProteinMPNN × 1 LM = 100 samples per scope, seed 0, temperature 0.5/0.5, `condition_on_antigen` and `condition_on_light_chain` true. S2 was to produce `selected_fv_sequences.fasta` (native control plus ranked distinct candidates); S3 was to fold each shortlist member with ABB2 (ImmuneBuilder), ABB3 onehot, ABB3-LM and ESMFold; S4 was to compute Kabsch CA superposition on the 5J13 Fv over HCDR1/HCDR2/HCDR3/HCDR123/Fv, rank by mean HCDR123 scRMSD across the four predictors, and keep CE loss and AAR as separate columns. Independent reviewers `monoclonal-evidence-reviewer-v2` and `monoclonal-benchmark-analyst` were registered in the delegation hierarchy (20 nodes across depths 1–3) to audit provenance before closure.

## 3. Workflow execution — Successful (`classification: 1`, `regression: 8.0/10`)

**Score justification:** six blocked attempts, then full chain, 44 structures, zero errors

**Evidence & limitations:** Cited: [provenance record](provenance.json), [execution log (`agent_scientist_log.md`)](../../../runs/TASK-016/run_001_igdesign_esmfold_20261128_051959_29cc97/logs/agent_scientist_log.md), [execution log (`execution_summary.md`)](../../../runs/TASK-016/run_001_igdesign_esmfold_20261128_051959_29cc97/logs/execution_summary.md), [run code (`original/code/_tmp_igdesign.py`)](../../../runs/TASK-016/run_001_igdesign_esmfold_20261128_051959_29cc97/code/original/code/_tmp_igdesign.py), [result package report](REPORT.md). Limitations: All primary stage artifacts are present in the repository.

Six stage attempts failed or were blocked before the completed chain emerged: S1_generate_hcdr123 r1–r3 all exited with return code 1 (the first referenced a nonexistent `run_stage_driver.py`, later ones fought manifest-key and `torch.load` `weights_only` incompatibilities in the pinned environment); S1_generate_hcdr3 r1 was blocked because the 5J13 PDB input lacked the SEQRES records the IgDesign dataset parser requires; S2 r1 and r2 and S4 r1, r2 were blocked for provenance reasons (replacement IDs or paths not matching declared producer outputs); S3 r1 blocked on a mismatched input path and S3 r2 exited 1.

The completed chain was S1_generate_hcdr123_r4, S1_generate_hcdr3_r2, S2_validity_shortlist_r3, S3_predictor_structures_r3, S4_scrmsd_package_r4 and S5_wfb_diagnostic_r2. It produced 200 IgDesign samples (100 per scope), an 11-member shortlist (native plus 10 candidates: 5 HCDR3-only, 5 HCDR123), 44 predicted structures (11 Fv × 4 predictors) and scRMSD over all 44 with zero errors. The native control reproduced the released positive-control ordering ABB2 < ABB3 < ABB3-LM < ESMFold on Fv scRMSD exactly; the S5 diagnostic folded the native with each predictor against its own prediction as target and was labelled non-comparable to the released crystal values.

## 4. Outcome — Accepted (`classification: 1`, `regression: 8.0/10`)

**Score justification:** gain predictor-specific; 'ABB2 whole-Fv did not support it'; no affinity

**Evidence & limitations:** Cited: [result package report](REPORT.md), [scientific report](scientific_report.md), [provenance record](provenance.json), [shortlist](shortlist.csv), [candidates table](candidates.csv), [metrics table](metrics.csv), [benchmark comparison (`specialist_vs_reference.md`)](../../../benchmark/evaluation/TASK-016/comparisons/specialist_vs_reference.md). Limitations: All primary stage artifacts are present in the repository.

HCDR123 1-shot AAR 0.761 and best-of-100 per-CDR maxima 0.875/1.000/0.667; HCDR3-only 1-shot 0.533 and best 0.667. Rank-1 hcdr3_05 reached mean HCDR123 scRMSD 1.901 Å versus the native control's 2.274 Å, but the gain was predictor-specific and ABB2 whole-Fv did not support it.

Native-control agreement with published values was within 0.04 Å for ESMFold HCDR3/HCDR123/Fv and within 0.02 Å for ABB3 Fv, while ABB2 HCDR3 differed by +0.44 Å because refinement was skipped, and those rows were marked `protocol_difference`. Among candidates, hcdr3_04 reached ESMFold HCDR3 scRMSD 1.425 Å against the native control's 4.607 Å, yet its ABB2 HCDR3 value of 2.555 Å exceeded the native 1.572 Å, so no cross-predictor advantage was claimed. Status flags: `status=completed`, `original_status=completed_with_reported_limitations`, `evidence_type=computational_evaluation`, `lineage.reused_results=false`, `base_run_ids=[]`; the base_vs_specialist record states that no controlled harness-superiority experiment was recorded. No affinity or function was measured.

## Supporting repository evidence

- [Task definition](../../../tasks/TASK-016-tslp-igdesign-cdr-redesign/task.md)
- [Benchmark definition](../../../benchmark/definitions/TASK-016/reference.md)
- [Run configuration](../../../config/tasks/TASK-016/run_001_igdesign_esmfold_20261128_051959_29cc97.json)
- [Workflow record](../../../runs/TASK-016/run_001_igdesign_esmfold_20261128_051959_29cc97/workflow.md)
- [Input manifest](../../../runs/TASK-016/run_001_igdesign_esmfold_20261128_051959_29cc97/input_manifest.json)
- [Execution log (`agent_scientist_log.md`)](../../../runs/TASK-016/run_001_igdesign_esmfold_20261128_051959_29cc97/logs/agent_scientist_log.md)
- [Execution log (`execution_summary.md`)](../../../runs/TASK-016/run_001_igdesign_esmfold_20261128_051959_29cc97/logs/execution_summary.md)
- [Run code (`original/code/_tmp_igdesign.py`)](../../../runs/TASK-016/run_001_igdesign_esmfold_20261128_051959_29cc97/code/original/code/_tmp_igdesign.py)
- [Run code (`original/code/_tmp_rl_structure.py`)](../../../runs/TASK-016/run_001_igdesign_esmfold_20261128_051959_29cc97/code/original/code/_tmp_rl_structure.py)
- [Run code (`original/code/build_shortlist.py`)](../../../runs/TASK-016/run_001_igdesign_esmfold_20261128_051959_29cc97/code/original/code/build_shortlist.py)
- [Run code (`original/code/canonicalize_outputs.py`)](../../../runs/TASK-016/run_001_igdesign_esmfold_20261128_051959_29cc97/code/original/code/canonicalize_outputs.py)
- [Run code (`original/code/compute_aar.py`)](../../../runs/TASK-016/run_001_igdesign_esmfold_20261128_051959_29cc97/code/original/code/compute_aar.py)
- [Run code (`original/code/compute_scrmsd.py`)](../../../runs/TASK-016/run_001_igdesign_esmfold_20261128_051959_29cc97/code/original/code/compute_scrmsd.py)
- [Result package report](REPORT.md)
- [Scientific report](scientific_report.md)
- [Provenance record](provenance.json)
- [Shortlist](shortlist.csv)
- [Candidates table](candidates.csv)
- [Metrics table](metrics.csv)
- [Benchmark comparison](benchmark_comparison.csv)
- [Archived run metadata](run.json)
- [Task benchmark comparison (`specialist_vs_reference.md`)](../../../benchmark/evaluation/TASK-016/comparisons/specialist_vs_reference.md)
