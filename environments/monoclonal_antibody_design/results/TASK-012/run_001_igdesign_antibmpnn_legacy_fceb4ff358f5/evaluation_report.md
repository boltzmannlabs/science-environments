# Evaluation report — TASK-012 / run_001_igdesign_antibmpnn_legacy_fceb4ff358f5

- **Task ID:** `TASK-012` (`task_012_acvr2b_igdesign_cdr_redesign`)
- **Run ID:** `run_001_igdesign_antibmpnn_legacy_fceb4ff358f5`
- **Machine-readable record:** [`evaluation.json`](evaluation.json)
- **Evaluation method:** `AI` (rubric-grounded AI scoring from archived repository evidence)
- **Evaluator:** `Nagajyothi12345`
- **Evaluation status:** `completed` — means all four stages were assessed from available repository evidence (no `null` stage scores), **even when the underlying scientific execution was `partial` or failed**. It does **not** imply that the underlying scientific run completed successfully.
- **Underlying run execution status:** `completed` (from [`provenance.json`](provenance.json); record kind: `scientific_execution_archive`)

## Score summary

| Stage | Classification | Label | Regression (0–10) | Score justification |
|---|---:|---|---:|---|
| `hypothesis_generation` | 1 | Valid | 9.0 | within native control self-consistency; 2.25 Å tripwire pre-declared |
| `workflow_planning` | 1 | Correct | 9.5 | frozen ledger sha; metric-agnostic pre-declared selection rule |
| `workflow_execution` | 1 | Successful | 8.5 | deadlock replaced; off-by-one and parser artifact fixed |
| `outcome` | 1 | Accepted | 8.0 | gain within run-to-run variation; holdout provenance unverified |

## Run context

**Record 1**  Packaged archive of the four-cell IgDesign + AntiBMPNN redesign with Boltz2 three-replicate evaluation · specialist.
**Verified session**  `task12_subagent_before_discovery_20261125T050234Z` · `20261124_111957_ed3122`.
**Chat-to-result support**  Yes · record 5.

## 1. Hypothesis generation — Valid (`classification: 1`, `regression: 9.0/10`)

**Score justification:** within native control self-consistency; 2.25 Å tripwire pre-declared

**Evidence & limitations:** Cited: [task definition](../../../tasks/TASK-012-acvr2b-igdesign-cdr-redesign/task.md), [benchmark definition](../../../benchmark/definitions/TASK-012/reference.md), [workflow record](../../../runs/TASK-012/run_001_igdesign_antibmpnn_legacy_fceb4ff358f5/workflow.md), [execution log (`agent_scientist_log.md`)](../../../runs/TASK-012/run_001_igdesign_antibmpnn_legacy_fceb4ff358f5/logs/agent_scientist_log.md), [scientific report](scientific_report.md). Limitations: All primary stage artifacts are present in the repository.

Two generators conditioned on the fixed 5NGV Bimagrumab–ACVR2B complex, each under an HCDR3-only and an HCDR123 mask, would yield redesigned heavy-chain CDRs whose antigen-free Fv geometry stays within the native control's self-consistency under Boltz2.

The reference was PDB 5NGV (2.00 Å, chains H = VH 113 aa resnum 2–114, L = VLκ 111 aa 2–112, A = ACVR2B ECD 93 aa 25–117 with 93/93 identity to UniProt Q13705), and the released `Bimagrumab-ACVR2B.csv` (SHA-256 `5775fdfa…cae9`, byte-identical to the benchmark-declared hash) supplied native CDRs HCDR1 `GYTFTSSY` (0-based 24–31), HCDR2 `INPVSGST` (49–56) and HCDR3 `ARGGWFDY` (95–102). IgDesign (rev 70431eef, ACVR2B-holdout checkpoints `7aa89778…`/`5ead311d…`) was expected to recover the native CDRs better than AntiBMPNN (`antibmpnn_020`) because it conditions on the light chain and antigen, and AntiBMPNN's backend-fixed temperature of 0.1 was expected to concentrate its samples. The control was the unmodified Bimagrumab Fv predicted through the identical Boltz2 Fv-only lane, with a pre-declared 2.25 Å tripwire.

## 2. Workflow planning — Correct (`classification: 1`, `regression: 9.5/10`)

**Score justification:** frozen ledger sha; metric-agnostic pre-declared selection rule

**Evidence & limitations:** Cited: [run configuration](../../../config/tasks/TASK-012/run_001_igdesign_antibmpnn_legacy_fceb4ff358f5.json), [workflow record](../../../runs/TASK-012/run_001_igdesign_antibmpnn_legacy_fceb4ff358f5/workflow.md), [input manifest](../../../runs/TASK-012/run_001_igdesign_antibmpnn_legacy_fceb4ff358f5/input_manifest.json), [run code (`aar_v2.py`)](../../../runs/TASK-012/run_001_igdesign_antibmpnn_legacy_fceb4ff358f5/code/aar_v2.py), [execution log (`agent_scientist_log.md`)](../../../runs/TASK-012/run_001_igdesign_antibmpnn_legacy_fceb4ff358f5/logs/agent_scientist_log.md). Limitations: All primary stage artifacts are present in the repository.

A 12-stage, 16-endpoint ledger (frozen sha `16bb2890…`) across four cells with a frozen benchmark protocol, an AntiBMPNN mask-encoding gate and a metric-agnostic selection rule.

The research phase (`antibody-specialist-v2` → `monoclonal-research-coordinator` → five workers: antigen `sa-0-64213dca`, tool scout `sa-1-2b4e3cf4`, benchmark analyst `sa-2-67f27c00`, workflow scientist `sa-0-aad488aa`, evidence reviewer `sa-0-ffd3256c`, 57 findings) produced the benchmark protocol with 0-based masks HCDR1 24–31, HCDR2 49–56, HCDR3 95–102 and VL fully protected. WF-A and WF-B ran IgDesign locally under the scheduler-held GPU lock (seed 0, knobs 10 decoding orders × 10 PMPNN sequences × 1 LM sequence = 100 samples, plus a 1-shot) for HCDR3-only and HCDR123; WF-C and WF-D ran AntiBMPNN remotely for the same two masks. SN0 hashed inputs, SN1 qualified IgDesign, SN2 was a 3-sample AntiBMPNN mask-gate probe, SN3 built and self-tested the scoring harness, and SN4 ran the native Boltz2 control in three replicates because Boltz2 exposes no seed field. Ranking was pre-declared as generator model score (IgDesign min summed ce_loss, AntiBMPNN max score), top-3 non-duplicate per cell, with scRMSD never used for selection.

## 3. Workflow execution — Successful (`classification: 1`, `regression: 8.5/10`)

**Score justification:** deadlock replaced; off-by-one and parser artifact fixed

**Evidence & limitations:** Cited: [provenance record](provenance.json), [execution log (`agent_scientist_log.md`)](../../../runs/TASK-012/run_001_igdesign_antibmpnn_legacy_fceb4ff358f5/logs/agent_scientist_log.md), [execution log (`execution_summary.md`)](../../../runs/TASK-012/run_001_igdesign_antibmpnn_legacy_fceb4ff358f5/logs/execution_summary.md), [run code (`aar_v2.py`)](../../../runs/TASK-012/run_001_igdesign_antibmpnn_legacy_fceb4ff358f5/code/aar_v2.py), [result package report](REPORT.md). Limitations: All primary stage artifacts are present in the repository.

402 samples passed integrity across eight cells; the AntiBMPNN mask encoding was resolved by probe; WFA self-deadlocked on a double flock and was replaced; 27 Boltz2 jobs scored nine shortlisted candidates.

The SN2 probe (job `6b05b5b61715676d0340605a`) established that `residue_positions_to_design` is a 1-based chain-sequence index, so the masks were encoded as HCDR3 `96-103` and HCDR123 `25-32,50-57,96-103`. WFA's first attempt self-deadlocked because the stage command called `flock` on the GPU lock the scheduler already held; it was replaced by WFA_v3 without scientific loss, and WFB_v2 was blocked and replaced the same way. The ledger shows SN0–SN3, EVAL, STRUCT and REPORT each blocked once and completed as `_v2`, with WFA reaching v3. All four AntiBMPNN cells verified at exact counts (1/100/1/100), 100% mask-conformant with L and A fixed; the returned CSV `light_chain` column dropped one terminal Trp (a parser artifact), so the evaluator used the FASTA as authoritative. An `embed_vh` off-by-one that produced 114-aa heavy chains was fixed. Native Boltz2 control replicates scored Fv 0.256/0.274/0.263 Å (mean 0.264 ± 0.009). WFB waited while sibling task_010 legitimately held the GPU lock. Nine shortlisted candidates received 3 Boltz2 replicates each (27 jobs). The bundle held 175 candidate records, 12 shortlist rows and 108 comparison rows.

## 4. Outcome — Accepted (`classification: 1`, `regression: 8.0/10`)

**Score justification:** gain within run-to-run variation; holdout provenance unverified

**Evidence & limitations:** Cited: [result package report](REPORT.md), [scientific report](scientific_report.md), [provenance record](provenance.json), [shortlist](shortlist.csv), [benchmark comparison](benchmark_comparison.csv), [benchmark comparison (`agent_scientist_vs_reference.md`)](../../../benchmark/evaluation/TASK-012/comparisons/agent_scientist_vs_reference.md). Limitations: All primary stage artifacts are present in the repository.

IgDesign HCDR3 1-shot recovery was 0.875 and best-of-100 0.875; `IgDesign_hcdr3_only_002` reached Fv 0.231 ± 0.029 Å against the 0.264 ± 0.009 Å native control, a difference within run-to-run variation.

Per-cell HCDR3 AAR: IgDesign 0.875 (1-shot) and 0.875 (best-of-100) in both scopes, AntiBMPNN 0.750 and 0.750–0.875; 100-pool aggregate AAR 0.750/0.783 (IgDesign) versus 0.696/0.747 (AntiBMPNN); distinct CDR tuples per 100 were 44/88 for IgDesign and 6/37 for AntiBMPNN at T 0.1. Boltz2 Fv scRMSD of the nine shortlisted candidates ranged 0.231–0.508 Å (deltas −0.033 to +0.244 Å versus the 0.264 Å control); AntiBMPNN_hcdr123_085 was the outlier at 0.508 ± 0.106 Å. The released ABB2/ABB3/ABB3-LM/ESMFold positive-control values (Fv 0.435/0.724/0.921/1.124 Å) were kept `source_reported` with no cross-predictor comparison. Limitations recorded: computational recovery/scRMSD only, no affinity; the ACVR2B-holdout checkpoint split provenance (whether 5NGV was excluded from fine-tuning) was unverified; the released KD column was excluded on a unit conflict. Run status `completed`.

## Supporting repository evidence

- [Task definition](../../../tasks/TASK-012-acvr2b-igdesign-cdr-redesign/task.md)
- [Benchmark definition](../../../benchmark/definitions/TASK-012/reference.md)
- [Run configuration](../../../config/tasks/TASK-012/run_001_igdesign_antibmpnn_legacy_fceb4ff358f5.json)
- [Workflow record](../../../runs/TASK-012/run_001_igdesign_antibmpnn_legacy_fceb4ff358f5/workflow.md)
- [Input manifest](../../../runs/TASK-012/run_001_igdesign_antibmpnn_legacy_fceb4ff358f5/input_manifest.json)
- [Execution log (`agent_scientist_log.md`)](../../../runs/TASK-012/run_001_igdesign_antibmpnn_legacy_fceb4ff358f5/logs/agent_scientist_log.md)
- [Execution log (`execution_summary.md`)](../../../runs/TASK-012/run_001_igdesign_antibmpnn_legacy_fceb4ff358f5/logs/execution_summary.md)
- [Run code (`aar_v2.py`)](../../../runs/TASK-012/run_001_igdesign_antibmpnn_legacy_fceb4ff358f5/code/aar_v2.py)
- [Run code (`build_bundle_parts.py`)](../../../runs/TASK-012/run_001_igdesign_antibmpnn_legacy_fceb4ff358f5/code/build_bundle_parts.py)
- [Run code (`evaluate_cells.py`)](../../../runs/TASK-012/run_001_igdesign_antibmpnn_legacy_fceb4ff358f5/code/evaluate_cells.py)
- [Run code (`hcdr123_100_v3.yaml`)](../../../runs/TASK-012/run_001_igdesign_antibmpnn_legacy_fceb4ff358f5/code/hcdr123_100_v3.yaml)
- [Run code (`hcdr123_1shot_v3.yaml`)](../../../runs/TASK-012/run_001_igdesign_antibmpnn_legacy_fceb4ff358f5/code/hcdr123_1shot_v3.yaml)
- [Run code (`hcdr3_100_v3.yaml`)](../../../runs/TASK-012/run_001_igdesign_antibmpnn_legacy_fceb4ff358f5/code/hcdr3_100_v3.yaml)
- [Result package report](REPORT.md)
- [Scientific report](scientific_report.md)
- [Provenance record](provenance.json)
- [Shortlist](shortlist.csv)
- [Benchmark comparison](benchmark_comparison.csv)
- [Task benchmark comparison (`agent_scientist_vs_reference.md`)](../../../benchmark/evaluation/TASK-012/comparisons/agent_scientist_vs_reference.md)
- [Task benchmark comparison (`agent_scientist_vs_specialist.md`)](../../../benchmark/evaluation/TASK-012/comparisons/agent_scientist_vs_specialist.md)
- [Task benchmark comparison (`specialist_vs_reference.md`)](../../../benchmark/evaluation/TASK-012/comparisons/specialist_vs_reference.md)
