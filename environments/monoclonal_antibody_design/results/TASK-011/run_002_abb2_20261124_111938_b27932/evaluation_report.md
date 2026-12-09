# Evaluation report — TASK-011 / run_002_abb2_20261124_111938_b27932

- **Task ID:** `TASK-011` (`task_011_il17a_igdesign_cdr_redesign`)
- **Run ID:** `run_002_abb2_20261124_111938_b27932`
- **Machine-readable record:** [`evaluation.json`](evaluation.json)
- **Evaluation method:** `AI` (rubric-grounded AI scoring from archived repository evidence)
- **Evaluator:** `Nagajyothi12345`
- **Evaluation status:** `completed` — means all four stages were assessed from available repository evidence (no `null` stage scores), **even when the underlying scientific execution was `partial` or failed**. It does **not** imply that the underlying scientific run completed successfully.
- **Underlying run execution status:** `partial` (from [`provenance.json`](provenance.json); record kind: `scientific_execution_archive`)

## Score summary

| Stage | Classification | Label | Regression (0–10) | Score justification |
|---|---:|---|---:|---|
| `hypothesis_generation` | 1 | Valid | 9.0 | identity-label and frozen matched-predictor control hypotheses stated |
| `workflow_planning` | 1 | Correct | 9.0 | protocol frozen before outcomes; fail-closed IL-17A arm rule |
| `workflow_execution` | 1 | Successful | 9.0 | HTTP controls; defects fixed on synthetic data before measurement |
| `outcome` | 1 | Accepted | 7.0 | reviewer warned objective remains blocked, not scientific completion |

## Run context

**Record 2**  Benchmark-recovery closure: identity gate, scope erratum and a matched ABodyBuilder2 native control · specialist.
**Verified session**  `task11_subagent` · `20261124_111938_b27932`.
**Chat-to-result support**  Yes · record 3.

## 1. Hypothesis generation — Valid (`classification: 1`, `regression: 9.0/10`)

**Score justification:** identity-label and frozen matched-predictor control hypotheses stated

**Evidence & limitations:** Cited: [task definition](../../../tasks/TASK-011-il17a-igdesign-cdr-redesign/task.md), [benchmark definition](../../../benchmark/definitions/TASK-011/reference.md), [workflow record](../../../runs/TASK-011/run_002_abb2_20261124_111938_b27932/workflow.md), [execution log (`agent_scientist_log.md`)](../../../runs/TASK-011/run_002_abb2_20261124_111938_b27932/logs/agent_scientist_log.md), [scientific report](scientific_report.md). Limitations: All primary stage artifacts are present in the repository.

The "IL17A" label on the released benchmark system would not survive a primary-source identity check, and a predictor-matched native control could be recomputed under a frozen protocol without touching the blocked IL-17A arm.

The recovery (ledger `benchmark_recovery_20261126T050919Z`, authorized 2026-11-26T05:09:19Z against issue report BM11-01/02/03) started from the observation that the IgDesign preprint's own Table 2 maps the "IL17A"/Afasevikumab system to PDB 6PPG with antigen chain G, which is deposited Interleukin-17F. The hypothesis was threefold: the CSV label is an assay label rather than structural antigen verification (BM11-01/02); the released ABB2/ABB3/ABB3-LM/ESMFold scRMSD rows are source-reported context that cannot be pooled with executed values (BM11-03); and an ABodyBuilder2 (ImmuneBuilder 1.2) native control, run in the same predictor family as the released ABB2 row under a protocol frozen before outcomes were inspected, would land on the expected ABB2 scale and so validate a matched comparison. The control was the native VH/VL (123/108 aa) predicted antigen-free from 6PPG geometry.

## 2. Workflow planning — Correct (`classification: 1`, `regression: 9.0/10`)

**Score justification:** protocol frozen before outcomes; fail-closed IL-17A arm rule

**Evidence & limitations:** Cited: [run configuration](../../../config/tasks/TASK-011/run_002_abb2_20261124_111938_b27932.json), [workflow record](../../../runs/TASK-011/run_002_abb2_20261124_111938_b27932/workflow.md), [input manifest](../../../runs/TASK-011/run_002_abb2_20261124_111938_b27932/input_manifest.json), [run code (`original/code/compute_matched_scrmsd.py`)](../../../runs/TASK-011/run_002_abb2_20261124_111938_b27932/code/original/code/compute_matched_scrmsd.py), [execution log (`agent_scientist_log.md`)](../../../runs/TASK-011/run_002_abb2_20261124_111938_b27932/logs/agent_scientist_log.md). Limitations: All primary stage artifacts are present in the repository.

Four versioned workflows under a fresh recovery ledger, a strict identity gate first, and a fail-closed rule for the exact IL-17A arm.

The plan had four arms: WF-A1 scope erratum and benchmark-source reconciliation, WF-B1 matched-predictor scRMSD with ABodyBuilder2 on antigen-free 6PPG geometry, WF-C1 a predicted IL-17A complex arm requiring explicit owner authorization, and WF-D1 the exact experimental IL-17A arm. Research went through `antibody-specialist-v2` → `monoclonal-research-coordinator`; the identity gate ran as `antigen-researcher-v2` (`sa-0-70f2a3f5`), reconciliation v2 as `antigen-researcher-v2` (`sa-0-f4cf36ae`), independent evidence review as `sa-0-c83f9e61` and the post-validation review as `monoclonal-evidence-reviewer-v2` (`sa-0-a551aa3a`). The matched protocol was frozen in `predictor_qualification_v1.json` before any outcome was seen: single Kabsch fit on the VH+VL framework excluding HCDR1 (26–33), HCDR2 (51–58), HCDR3 (97–112) and VL 24–34/50–56/89–97; backbone N/CA/C/O; regions HCDR1/HCDR2/HCDR3/HCDR123/Fv in Å; sequence identity of the predicted chains to the submitted VH/VL checked before scoring; and no selection toward a favorable predictor. Prior candidates and Boltz2 geometry were to be reused by SHA-256 with IL-17F/antigen-free scope labels.

## 3. Workflow execution — Successful (`classification: 1`, `regression: 9.0/10`)

**Score justification:** HTTP controls; defects fixed on synthetic data before measurement

**Evidence & limitations:** Cited: [provenance record](provenance.json), [execution log (`agent_scientist_log.md`)](../../../runs/TASK-011/run_002_abb2_20261124_111938_b27932/logs/agent_scientist_log.md), [execution log (`execution_summary.md`)](../../../runs/TASK-011/run_002_abb2_20261124_111938_b27932/logs/execution_summary.md), [run code (`original/code/compute_matched_scrmsd.py`)](../../../runs/TASK-011/run_002_abb2_20261124_111938_b27932/code/original/code/compute_matched_scrmsd.py), [result package report](REPORT.md). Limitations: underlying run `execution_status` is `partial` in `provenance.json`.

Identity gate, reconciliation and erratum completed; two ABodyBuilder2 implementation defects were fixed before the measurement was accepted; the exact IL-17A arm was closed fail-closed without any design or evaluation.

The identity gate (ANTIGEN.001–008, all `supported`) found that all 179 CSV rows carry Target='IL17A' as an assay label with no PDB ID, chain or antigen sequence, that 6PPG chains F/G are IL-17F (UniProt Q96PD4), that IL-17A complexes exist only with other antibodies (2VXS, 8DY5, 8DY1, 9SFX, 7WKX, 9SG0, 8B7W, 7Z2M), and that Thera-SAbDab's 'IL17A' annotation conflicts with the PDB title. Reconciliation v2 re-ran every RCSB query with HTTP status capture: 'afasevikumab' and 'IL17A AND afasevikumab' returned 204 with an empty JSON-typed body, validated by a nonsense-string negative control (204) and an 'interleukin' positive control (200, total_count=16918), so the earlier rate-limit uncertainty was resolved to confirmed negative. The transcription check found 20/20 released values matching the hashed CSV at four decimals. ABodyBuilder2 (Zenodo 7258553 weights, torch 2.10.0+cu128, 24,116 MiB VRAM and 13,672 MiB RAM free at qualification) predicted the native VH/VL; an IMGT insertion-code residue-ID lookup was fixed by sequential-index alignment and an inverted Kabsch rotation was fixed to U@Vt and verified on synthetic data before the measurement was accepted. The ledger shows `S_matched_scrmsd_v1` and `_v2` blocked and `_v3` completed, with `S_predictor_qualify_v1` superseded by `S_package_v2`.

## 4. Outcome — Accepted (`classification: 1`, `regression: 7.0/10`)

**Score justification:** reviewer warned objective remains blocked, not scientific completion

**Evidence & limitations:** Cited: [result package report](REPORT.md), [scientific report](scientific_report.md), [provenance record](provenance.json), [shortlist](shortlist.csv), [candidates table](candidates.csv), [metrics table](metrics.csv), [benchmark comparison (`specialist_vs_reference.md`)](../../../benchmark/evaluation/TASK-011/comparisons/specialist_vs_reference.md). Limitations: All primary stage artifacts are present in the repository.

The executed ABB2 native control (Fv 0.6553 Å) sat on the ABB2 scale; the exact IL-17A objective stayed blocked and no candidate was re-scored or newly generated.

Executed ABB2 native-control scRMSD was HCDR1 0.5055, HCDR2 0.4190, HCDR3 0.4908, HCDR123 0.4777 and Fv 0.6553 Å, against released ABB2 0.4138/0.4536/0.5041/0.4705/0.4109 Å, with sequence identity verified for both chains. The measurement is antigen-free 6PPG (IL-17F) Fv geometry and is neither the published benchmark reproduction nor IL-17A binding evidence. WF-C1 stayed NOT STARTED and WF-D1 was HARD-BLOCKED in `il17a_target_blocker_v1.md` on the missing experimental IL-17A + Afasevikumab complex (chain IDs, residue map, construct boundaries and isoform). The post-validation review (`sa-0-a551aa3a`) returned `accept_with_notes` with nine findings, eight `info` and one `warning` (pvrev-009: the objective remains blocked and is not scientific completion), and confirmed all nine frozen artifacts byte-identical to the manifest. `matched_reference_finding.json` records `matched_reference_numeric_gain: false` and `confirmed_paper_equivalent_benchmark_win: false`; `base_vs_specialist.json` records `matched_antibody_reference_gain: false` and status `no_packaged_base_agent_run`. The run status is `partial`, original status `closed_with_exact_IL17A_objective_blocked`.

## Supporting repository evidence

- [Task definition](../../../tasks/TASK-011-il17a-igdesign-cdr-redesign/task.md)
- [Benchmark definition](../../../benchmark/definitions/TASK-011/reference.md)
- [Run configuration](../../../config/tasks/TASK-011/run_002_abb2_20261124_111938_b27932.json)
- [Workflow record](../../../runs/TASK-011/run_002_abb2_20261124_111938_b27932/workflow.md)
- [Input manifest](../../../runs/TASK-011/run_002_abb2_20261124_111938_b27932/input_manifest.json)
- [Execution log (`agent_scientist_log.md`)](../../../runs/TASK-011/run_002_abb2_20261124_111938_b27932/logs/agent_scientist_log.md)
- [Execution log (`execution_summary.md`)](../../../runs/TASK-011/run_002_abb2_20261124_111938_b27932/logs/execution_summary.md)
- [Run code (`original/code/compute_matched_scrmsd.py`)](../../../runs/TASK-011/run_002_abb2_20261124_111938_b27932/code/original/code/compute_matched_scrmsd.py)
- [Result package report](REPORT.md)
- [Scientific report](scientific_report.md)
- [Provenance record](provenance.json)
- [Shortlist](shortlist.csv)
- [Candidates table](candidates.csv)
- [Metrics table](metrics.csv)
- [Benchmark comparison](benchmark_comparison.csv)
- [Archived run metadata](run.json)
- [Task benchmark comparison (`specialist_vs_reference.md`)](../../../benchmark/evaluation/TASK-011/comparisons/specialist_vs_reference.md)
