# Evaluation report — TASK-015 / run_006_igdesign_abb2_20261128_051909_472466

- **Task ID:** `TASK-015` (`task_015_il36r_igdesign_cdr_redesign`)
- **Run ID:** `run_006_igdesign_abb2_20261128_051909_472466`
- **Machine-readable record:** [`evaluation.json`](evaluation.json)
- **Evaluation method:** `AI` (rubric-grounded AI scoring from archived repository evidence)
- **Evaluator:** `Nagajyothi12345`
- **Evaluation status:** `completed` — means all four stages were assessed from available repository evidence (no `null` stage scores), **even when the underlying scientific execution was `partial` or failed**. It does **not** imply that the underlying scientific run completed successfully.
- **Underlying run execution status:** `completed` (from [`provenance.json`](provenance.json); record kind: `scientific_execution_archive`)

## Score summary

| Stage | Classification | Label | Regression (0–10) | Score justification |
|---|---:|---|---:|---|
| `hypothesis_generation` | 1 | Valid | 8.5 | confirm earlier negative or find regional or whole-Fv gain |
| `workflow_planning` | 1 | Correct | 9.5 | pre-frozen gate band 0.50/0.30 A; native-first scoring |
| `workflow_execution` | 1 | Successful | 9.0 | traceability findings recorded rather than concealed |
| `outcome` | 1 | Accepted | 8.5 | no whole-Fv gain; Boltz2 rows UNAVAILABLE-not-zero |

## Run context

**Record 6**  Authoritative specialist alternatives package · specialist.
**Verified session**  `task15_subagent` · `20261128_051909_472466`.
**Chat-to-result support**  Yes · record 9.

## 1. Hypothesis generation — Valid (`classification: 1`, `regression: 8.5/10`)

**Score justification:** confirm earlier negative or find regional or whole-Fv gain

**Evidence & limitations:** Cited: [task definition](../../../tasks/TASK-015-il36r-igdesign-cdr-redesign/task.md), [benchmark definition](../../../benchmark/definitions/TASK-015/reference.md), [workflow record](../../../runs/TASK-015/run_006_igdesign_abb2_20261128_051909_472466/workflow.md), [execution log (`agent_scientist_log.md`)](../../../runs/TASK-015/run_006_igdesign_abb2_20261128_051909_472466/logs/agent_scientist_log.md), [scientific report](scientific_report.md). Limitations: All primary stage artifacts are present in the repository.

ABB2 and ABB3 onehot folds scored against the experimental 6U6U Fv could show whether new IgDesign (Arm B), re-selected IgDesign (Arm A) or conservative (Arm C) Spesolimab designs improve on the earlier candidate set or on the native, where the earlier Boltz2 phase had left a valid negative.

The 28 November specialist session (phase `alternatives_20261128T170632Z` of `run_001_subagent_20261128T051639Z`) tested whether a qualified local structural evaluation using the same experimental reference for both predictors would confirm the earlier negative (prior ABB2 best candidate 0.5210 Å against prior native 0.4611 Å) or find a regional or whole-Fv gain. The earlier phase's own numbers were retained unchanged as the baseline, and DESIGN_B's intended epitope-restricted conditioning was a sub-hypothesis that the pinned checkout's missing `igdesign.structure_utils.crop` made impossible.

## 2. Workflow planning — Correct (`classification: 1`, `regression: 9.5/10`)

**Score justification:** pre-frozen gate band 0.50/0.30 A; native-first scoring

**Evidence & limitations:** Cited: [run configuration](../../../config/tasks/TASK-015/run_006_igdesign_abb2_20261128_051909_472466.json), [workflow record](../../../runs/TASK-015/run_006_igdesign_abb2_20261128_051909_472466/workflow.md), [input manifest](../../../runs/TASK-015/run_006_igdesign_abb2_20261128_051909_472466/input_manifest.json), [run code (`original/src/code/calculator_checks.py`)](../../../runs/TASK-015/run_006_igdesign_abb2_20261128_051909_472466/code/original/src/code/calculator_checks.py), [execution log (`agent_scientist_log.md`)](../../../runs/TASK-015/run_006_igdesign_abb2_20261128_051909_472466/logs/agent_scientist_log.md). Limitations: All primary stage artifacts are present in the repository.

Three arms with pre-declared labels (DESIGN_A reuse-and-reselect from the 280-row source pool, DESIGN_B 24 new IgDesign draws with seed 101 under global antigen conditioning, DESIGN_C conservative single-CDR substitution), a 22-distinct-candidate plus native panel under a 24+1 ceiling, native-first scoring with a pre-frozen gate band (0.50 Å per CDR, 0.30 Å Fv against each predictor's own released native row), one Kabsch fit on VH+VL framework excluding VH CDRs and VL 24–34/50–56/89–97, backbone N/Cα/C/O atoms, no predictor averaging.

The protocol fixed the trimmed `complex_hlr_6u6u.pdb` (sha 0c41871e…) as the shared reference, asserted exact predicted-VH/VL sequence echo for every member, and kept the corrected NLL direction (lower is better) for DESIGN_A reselection. Source-reported ABB2/ABB3/ABB3-LM/ESMFold rows were reference context only; ABB3-LM (ProtT5) was unavailable because weights were network-blocked; the 22 pending Boltz2 jobs were left accepted/unknown with no resubmission or cancellation.

## 3. Workflow execution — Successful (`classification: 1`, `regression: 9.0/10`)

**Score justification:** traceability findings recorded rather than concealed

**Evidence & limitations:** Cited: [provenance record](provenance.json), [execution log (`agent_scientist_log.md`)](../../../runs/TASK-015/run_006_igdesign_abb2_20261128_051909_472466/logs/agent_scientist_log.md), [execution log (`execution_summary.md`)](../../../runs/TASK-015/run_006_igdesign_abb2_20261128_051909_472466/logs/execution_summary.md), [run code (`original/src/code/calculator_checks.py`)](../../../runs/TASK-015/run_006_igdesign_abb2_20261128_051909_472466/code/original/src/code/calculator_checks.py), [result package report](REPORT.md). Limitations: All primary stage artifacts are present in the repository.

Arms produced 16 reselected (A), 24 draws / 24 distinct / 5 panel-eligible (B) and 1 eligible minimal variant (C); 22 distinct candidates plus native were scored per predictor with zero native-passthrough designs. ABB2 native 0.4611 Å (gate PASS), best new `B_new_igdesign_1` 0.4794 Å; ABB3 onehot native 0.6548 Å (PASS), best `A_antibmpnn_hcdr3_sel4` 0.6597 Å.

Two traceability findings were recorded rather than concealed: FRV-GATE-02 (an ABB3 `published_row` metadata label corrected in `raw/abb3_alt_scrmsd_v3.json`; scores unchanged) and FRV-TRACE-01 (the EVAL_ABB2 ledger evidence hash referred to bytes superseded by a deterministic re-score after a predictor-label patch; numeric values unchanged). Packaging into `run_006` submitted no jobs (`lineage.relationship`: new record for existing specialist execution, `reused_results=false`).

## 4. Outcome — Accepted (`classification: 1`, `regression: 8.5/10`)

**Score justification:** no whole-Fv gain; Boltz2 rows UNAVAILABLE-not-zero

**Evidence & limitations:** Cited: [result package report](REPORT.md), [scientific report](scientific_report.md), [provenance record](provenance.json), [shortlist](shortlist.csv), [candidates table](candidates.csv), [metrics table](metrics.csv), [benchmark comparison (`agent_scientist_vs_reference.md`)](../../../benchmark/evaluation/TASK-015/comparisons/agent_scientist_vs_reference.md). Limitations: All primary stage artifacts are present in the repository.

No whole-Fv gain: ABB2 0.4611 → 0.4794 Å (0.0183 Å above native, but 0.0416 Å closer than the prior best candidate 0.5210 Å); ABB3 0.6548 → 0.6597 Å (0.0049 Å above native). Regional gain only: ABB2 HCDR2 0.5628 → 0.3992 Å (`B_new_igdesign_1`); `matched_reference_finding.json` records `matched_antibody_reference_gain=true`, `published_benchmark_superiority_confirmed=false`; `base_vs_specialist.json` is `not_a_controlled_agent_comparison` with `controlled_harness_superiority_established=false`.

Status `completed`, `original_status=completed_with_reported_limitations`, `evidence_type=computational_evaluation`; `benchmark_comparison.csv` carries 20 source-reported rows, 23×2 computed rows, 2 prior-computed rows and 23 Boltz2 `external_queue_pending` rows marked UNAVAILABLE-not-zero. Not established: whole-Fv or HCDR3 improvement over the native under either predictor, any Boltz2 value, ABB3-LM, epitope-restricted conditioning, binding or function.

## Supporting repository evidence

- [Task definition](../../../tasks/TASK-015-il36r-igdesign-cdr-redesign/task.md)
- [Benchmark definition](../../../benchmark/definitions/TASK-015/reference.md)
- [Run configuration](../../../config/tasks/TASK-015/run_006_igdesign_abb2_20261128_051909_472466.json)
- [Workflow record](../../../runs/TASK-015/run_006_igdesign_abb2_20261128_051909_472466/workflow.md)
- [Input manifest](../../../runs/TASK-015/run_006_igdesign_abb2_20261128_051909_472466/input_manifest.json)
- [Execution log (`agent_scientist_log.md`)](../../../runs/TASK-015/run_006_igdesign_abb2_20261128_051909_472466/logs/agent_scientist_log.md)
- [Execution log (`execution_summary.md`)](../../../runs/TASK-015/run_006_igdesign_abb2_20261128_051909_472466/logs/execution_summary.md)
- [Run code (`original/src/code/calculator_checks.py`)](../../../runs/TASK-015/run_006_igdesign_abb2_20261128_051909_472466/code/original/src/code/calculator_checks.py)
- [Run code (`original/src/code/compute_e2_aar.py`)](../../../runs/TASK-015/run_006_igdesign_abb2_20261128_051909_472466/code/original/src/code/compute_e2_aar.py)
- [Run code (`original/src/code/compute_e2_aar_scoped.py`)](../../../runs/TASK-015/run_006_igdesign_abb2_20261128_051909_472466/code/original/src/code/compute_e2_aar_scoped.py)
- [Run code (`original/src/code/eval_abb2_scrmsd.py`)](../../../runs/TASK-015/run_006_igdesign_abb2_20261128_051909_472466/code/original/src/code/eval_abb2_scrmsd.py)
- [Run code (`original/src/code/eval_abb3_scrmsd.py`)](../../../runs/TASK-015/run_006_igdesign_abb2_20261128_051909_472466/code/original/src/code/eval_abb3_scrmsd.py)
- [Run code (`original/src/code/run_abb2_lib.py`)](../../../runs/TASK-015/run_006_igdesign_abb2_20261128_051909_472466/code/original/src/code/run_abb2_lib.py)
- [Result package report](REPORT.md)
- [Scientific report](scientific_report.md)
- [Provenance record](provenance.json)
- [Shortlist](shortlist.csv)
- [Candidates table](candidates.csv)
- [Metrics table](metrics.csv)
- [Benchmark comparison](benchmark_comparison.csv)
- [Archived run metadata](run.json)
- [Task benchmark comparison (`agent_scientist_vs_reference.md`)](../../../benchmark/evaluation/TASK-015/comparisons/agent_scientist_vs_reference.md)
- [Task benchmark comparison (`agent_scientist_vs_specialist.md`)](../../../benchmark/evaluation/TASK-015/comparisons/agent_scientist_vs_specialist.md)
- [Task benchmark comparison (`specialist_vs_reference.md`)](../../../benchmark/evaluation/TASK-015/comparisons/specialist_vs_reference.md)
