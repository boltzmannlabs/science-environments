# Evaluation report — TASK-011 / run_001_igdesign_antibmpnn_20261124_111938_b27932

- **Task ID:** `TASK-011` (`task_011_il17a_igdesign_cdr_redesign`)
- **Run ID:** `run_001_igdesign_antibmpnn_20261124_111938_b27932`
- **Machine-readable record:** [`evaluation.json`](evaluation.json)
- **Evaluation method:** `AI` (rubric-grounded AI scoring from archived repository evidence)
- **Evaluator:** `Nagajyothi12345`
- **Evaluation status:** `completed` — means all four stages were assessed from available repository evidence (no `null` stage scores), **even when the underlying scientific execution was `partial` or failed**. It does **not** imply that the underlying scientific run completed successfully.
- **Underlying run execution status:** `completed` (from [`provenance.json`](provenance.json); record kind: `scientific_execution_archive`)

## Score summary

| Stage | Classification | Label | Regression (0–10) | Score justification |
|---|---:|---|---:|---|
| `hypothesis_generation` | 1 | Valid | 8.5 | recover native CDRs, stay structurally close; unmodified Fv control |
| `workflow_planning` | 1 | Correct | 9.0 | sequence identity verified before scoring; masks positionally verified |
| `workflow_execution` | 1 | Successful | 7.5 | transposed Kabsch caught by control; review dispatch blocked |
| `outcome` | 1 | Accepted | 6.5 | IL-17F-conditioned results only; no IL-17A binding tested |

## Run context

**Record 1**  Completed computation on a related reference · specialist.
**Verified session**  `task11_subagent` · `20261124_111938_b27932`.
**Chat-to-result support**  Partial · record 3.

## 1. Hypothesis generation — Valid (`classification: 1`, `regression: 8.5/10`)

**Score justification:** recover native CDRs, stay structurally close; unmodified Fv control

**Evidence & limitations:** Cited: [task definition](../../../tasks/TASK-011-il17a-igdesign-cdr-redesign/task.md), [benchmark definition](../../../benchmark/definitions/TASK-011/reference.md), [workflow record](../../../runs/TASK-011/run_001_igdesign_antibmpnn_20261124_111938_b27932/workflow.md), [execution log (`agent_scientist_log.md`)](../../../runs/TASK-011/run_001_igdesign_antibmpnn_20261124_111938_b27932/logs/agent_scientist_log.md), [scientific report](scientific_report.md). Limitations: All primary stage artifacts are present in the repository.

Masked IgDesign reconstruction of the Afasevikumab heavy-chain CDRs on the 6PPG Fv should recover the native CDRs and stay structurally close to the crystal Fv, with HCDR3 the hardest region.

The session conditioned generation on PDB 6PPG (X-ray 2.75 Å), the only deposited Afasevikumab (MCAF5352A) complex, using the released `Afasevikumab-IL17A.csv` (SHA-256 `71aeb844…dd44`) positive-control CDRs HCDR1 `GFTFDDYA` (VH 26–33), HCDR2 `INWSSGGI` (51–58) and HCDR3 `ARDIGGFGEFYWNFGL` (97–112, 16 aa). The CSV VH/VL were verified as exact 1-based prefixes of 6PPG chains H/L. A PDB search confirmed 6PPG is the only deposited complex and that its antigen is the IL-17FF homodimer (chains F, G), not IL-17A; contact analysis (198/209 heavy-atom contacts below 5 Å to VH/VL on chain F versus crystal-packing contacts only on chain G) selected chain F as the antigen-conditioning chain. The native sequence was held only in the evaluator, never in the generation config, and the unmodified Fv was the same-protocol control for every scRMSD measurement.

## 2. Workflow planning — Correct (`classification: 1`, `regression: 9.0/10`)

**Score justification:** sequence identity verified before scoring; masks positionally verified

**Evidence & limitations:** Cited: [run configuration](../../../config/tasks/TASK-011/run_001_igdesign_antibmpnn_20261124_111938_b27932.json), [workflow record](../../../runs/TASK-011/run_001_igdesign_antibmpnn_20261124_111938_b27932/workflow.md), [input manifest](../../../runs/TASK-011/run_001_igdesign_antibmpnn_20261124_111938_b27932/input_manifest.json), [run code (`analyze_boltz2.py`)](../../../runs/TASK-011/run_001_igdesign_antibmpnn_20261124_111938_b27932/code/analyze_boltz2.py), [execution log (`agent_scientist_log.md`)](../../../runs/TASK-011/run_001_igdesign_antibmpnn_20261124_111938_b27932/logs/agent_scientist_log.md). Limitations: All primary stage artifacts are present in the repository.

Five workflows on one Fv: two IgDesign masked-reconstruction scopes, two AntiBMPNN fixed-backbone redesign scopes and a 12-candidate plus native Boltz2 panel, under a 10-stage ledger.

The plan imported at 14:4xZ carried 10 stages and 5 endpoints. IgDesign (rev 70431eef, local fp16 wrapper) ran twice under the exclusive GPU lock: HCDR3-only (VH 97–112) and HCDR123 (26–33/51–58/97–112), each as 1-shot plus 100 samples, with the framework and the paired VL preserved. AntiBMPNN (`antibmpnn_020`, remote) covered the same two masks with 40 sequences per job, masks positionally verified after download. The evaluation lane was Boltz2 antigen-free Fv prediction of a loss/score-ordered panel of 12 candidates plus the native control (13 models), scored as backbone N/CA/C/O scRMSD after one Kabsch fit on the VH+VL framework excluding HCDR1/2/3 and VL 24–34/50–56/89–97, with every model's sequence identity to its submitted VH/VL verified before scoring. Remote AntiBMPNN submissions were allowed to run while the local GPU lock was held.

## 3. Workflow execution — Successful (`classification: 1`, `regression: 7.5/10`)

**Score justification:** transposed Kabsch caught by control; review dispatch blocked

**Evidence & limitations:** Cited: [provenance record](provenance.json), [execution log (`agent_scientist_log.md`)](../../../runs/TASK-011/run_001_igdesign_antibmpnn_20261124_111938_b27932/logs/agent_scientist_log.md), [execution log (`execution_summary.md`)](../../../runs/TASK-011/run_001_igdesign_antibmpnn_20261124_111938_b27932/logs/execution_summary.md), [run code (`analyze_boltz2.py`)](../../../runs/TASK-011/run_001_igdesign_antibmpnn_20261124_111938_b27932/code/analyze_boltz2.py), [result package report](REPORT.md). Limitations: All primary stage artifacts are present in the repository.

202 IgDesign samples, 80 AntiBMPNN sequences and 13 Boltz2 models were produced; four Boltz2 submissions were excluded on payload or service defects and a transposed Kabsch rotation was caught by the native control.

IgDesign delivered 202 samples (1-shot + 100 per scope; HCDR3 released 14:47:44Z), AntiBMPNN jobs `6b05a35d…` (HCDR3) and `6b05a36d…` (HCDR123) each returned 40 mask-verified sequences, and the AAR and the 12-plus-native panel were assembled at 14:5xZ. Thirteen Boltz2 jobs were submitted between 14:58 and 15:05Z; two hand-typed payloads were excluded for transcription errors (one corrupted CDR3, one duplicated native payload), one submission failed service-side with an empty PDB and was replaced by a linked resubmission, and one duplicate native payload was caught, all logged in `raw/boltz2_job_map.json`. The first scRMSD pass inflated every value about 20-fold because the local Kabsch implementation transposed the rotation; the native-control sanity check exposed it, the fit was corrected, and all 13 members were re-scored. Research dispatch hit a provider rate limit at 12:1xZ, the local generation stages stayed scheduler-pending on RAM admission, and the specialist-hierarchy review dispatch was blocked by an empty conversation snapshot at 16:0xZ, so the run closed as `completed_computational_execution_review_pending`.

## 4. Outcome — Accepted (`classification: 1`, `regression: 6.5/10`)

**Score justification:** IL-17F-conditioned results only; no IL-17A binding tested

**Evidence & limitations:** Cited: [result package report](REPORT.md), [scientific report](scientific_report.md), [provenance record](provenance.json), [shortlist](shortlist.csv), [candidates table](candidates.csv), [metrics table](metrics.csv), [benchmark comparison (`specialist_vs_reference.md`)](../../../benchmark/evaluation/TASK-011/comparisons/specialist_vs_reference.md). Limitations: All primary stage artifacts are present in the repository.

Best-of-100 HCDR1/HCDR2 recovery reached 0.875/1.000 but HCDR3 only 0.6875; every candidate had larger Fv deviation than the 0.6316 Å native control, best `igdesign_hcdr3_top1` at 0.8161 Å.

HCDR3-only native recovery was 0.5000 (1-shot) and 0.6875 (best-of-100) with pool mean 0.518; HCDR123 1-shot was 0.75/0.75/0.4375 and best-of-100 0.875/1.000/0.6875 (pool means 0.780/0.840/0.518). All 12 designs kept the native VL and VH framework exactly with edits inside the declared masks. Fv scRMSD spanned 0.82–1.48 Å against the native control's 0.6316 Å (HCDR3 0.4902, HCDR123 0.4468); `igdesign_hcdr3_top1` led at 0.8161 Å and `igdesign_hcdr123_top3` had the lowest HCDR3 deviation at 1.4138 Å. VH pLDDT was 94.6–97.7 for all 13 models. The 41-row `benchmark_comparison.csv` placed the Boltz2 native control (0.38/0.42/0.49/0.45/0.63 Å) beside the released ABB2 0.414/0.454/0.504/0.471/0.411, ABB3, ABB3-LM and ESMFold rows as reference context only, since the predictors differ. No affinity or activity was measured, and no IL-17A binding was tested because the conditioning antigen was IL-17F.

## Supporting repository evidence

- [Task definition](../../../tasks/TASK-011-il17a-igdesign-cdr-redesign/task.md)
- [Benchmark definition](../../../benchmark/definitions/TASK-011/reference.md)
- [Run configuration](../../../config/tasks/TASK-011/run_001_igdesign_antibmpnn_20261124_111938_b27932.json)
- [Workflow record](../../../runs/TASK-011/run_001_igdesign_antibmpnn_20261124_111938_b27932/workflow.md)
- [Input manifest](../../../runs/TASK-011/run_001_igdesign_antibmpnn_20261124_111938_b27932/input_manifest.json)
- [Execution log (`agent_scientist_log.md`)](../../../runs/TASK-011/run_001_igdesign_antibmpnn_20261124_111938_b27932/logs/agent_scientist_log.md)
- [Execution log (`execution_summary.md`)](../../../runs/TASK-011/run_001_igdesign_antibmpnn_20261124_111938_b27932/logs/execution_summary.md)
- [Execution log (`igdesign_hcdr123_100.log`)](../../../runs/TASK-011/run_001_igdesign_antibmpnn_20261124_111938_b27932/logs/igdesign_hcdr123_100.log)
- [Execution log (`igdesign_hcdr123_1shot.log`)](../../../runs/TASK-011/run_001_igdesign_antibmpnn_20261124_111938_b27932/logs/igdesign_hcdr123_1shot.log)
- [Execution log (`igdesign_hcdr3_100.log`)](../../../runs/TASK-011/run_001_igdesign_antibmpnn_20261124_111938_b27932/logs/igdesign_hcdr3_100.log)
- [Execution log (`igdesign_hcdr3_1shot.log`)](../../../runs/TASK-011/run_001_igdesign_antibmpnn_20261124_111938_b27932/logs/igdesign_hcdr3_1shot.log)
- [Run code (`analyze_boltz2.py`)](../../../runs/TASK-011/run_001_igdesign_antibmpnn_20261124_111938_b27932/code/analyze_boltz2.py)
- [Run code (`build_panel.py`)](../../../runs/TASK-011/run_001_igdesign_antibmpnn_20261124_111938_b27932/code/build_panel.py)
- [Run code (`compute_aar.py`)](../../../runs/TASK-011/run_001_igdesign_antibmpnn_20261124_111938_b27932/code/compute_aar.py)
- [Run code (`hcdr123_100.yaml`)](../../../runs/TASK-011/run_001_igdesign_antibmpnn_20261124_111938_b27932/code/hcdr123_100.yaml)
- [Run code (`hcdr123_1shot.yaml`)](../../../runs/TASK-011/run_001_igdesign_antibmpnn_20261124_111938_b27932/code/hcdr123_1shot.yaml)
- [Run code (`hcdr3_100.yaml`)](../../../runs/TASK-011/run_001_igdesign_antibmpnn_20261124_111938_b27932/code/hcdr3_100.yaml)
- [Result package report](REPORT.md)
- [Scientific report](scientific_report.md)
- [Provenance record](provenance.json)
- [Shortlist](shortlist.csv)
- [Candidates table](candidates.csv)
- [Metrics table](metrics.csv)
- [Benchmark comparison](benchmark_comparison.csv)
- [Archived run metadata](run.json)
- [Task benchmark comparison (`specialist_vs_reference.md`)](../../../benchmark/evaluation/TASK-011/comparisons/specialist_vs_reference.md)
