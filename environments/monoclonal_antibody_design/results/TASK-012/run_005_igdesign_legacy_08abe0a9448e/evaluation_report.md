# Evaluation report — TASK-012 / run_005_igdesign_legacy_08abe0a9448e

- **Task ID:** `TASK-012` (`task_012_acvr2b_igdesign_cdr_redesign`)
- **Run ID:** `run_005_igdesign_legacy_08abe0a9448e`
- **Machine-readable record:** [`evaluation.json`](evaluation.json)
- **Evaluation method:** `AI` (rubric-grounded AI scoring from archived repository evidence)
- **Evaluator:** `Nagajyothi12345`
- **Evaluation status:** `completed` — means all four stages were assessed from available repository evidence (no `null` stage scores), **even when the underlying scientific execution was `partial` or failed**. It does **not** imply that the underlying scientific run completed successfully.
- **Underlying run execution status:** `completed` (from [`provenance.json`](provenance.json); record kind: `scientific_execution_archive`)

## Score summary

| Stage | Classification | Label | Regression (0–10) | Score justification |
|---|---:|---|---:|---|
| `hypothesis_generation` | 1 | Valid | 8.0 | clear native 0.4434 Å bar; hypothesis reconstructed from report |
| `workflow_planning` | 1 | Correct | 8.0 | top-10 per scope by summed loss; one identical AF2 protocol |
| `workflow_execution` | 1 | Successful | 6.5 | no job IDs or incidents; log is retrospective summary only |
| `outcome` | 1 | Accepted | 7.0 | 17/20 matched or beat native bar; chat unverified |

## Run context

**Record 2**  Earlier IgDesign-only run with AlphaFold2-Multimer v3 evaluation of 20 candidates · normal agent.
**Chat-to-result support**  Unverified.

## 1. Hypothesis generation — Valid (`classification: 1`, `regression: 8.0/10`)

**Score justification:** clear native 0.4434 Å bar; hypothesis reconstructed from report

**Evidence & limitations:** Cited: [task definition](../../../tasks/TASK-012-acvr2b-igdesign-cdr-redesign/task.md), [benchmark definition](../../../benchmark/definitions/TASK-012/reference.md), [workflow record](../../../runs/TASK-012/run_005_igdesign_legacy_08abe0a9448e/workflow.md), [execution log (`agent_scientist_log.md`)](../../../runs/TASK-012/run_005_igdesign_legacy_08abe0a9448e/logs/agent_scientist_log.md), [scientific report](scientific_report.md). Limitations: All primary stage artifacts are present in the repository.

Reference-backbone-conditioned IgDesign redesign of the Bimagrumab heavy-chain CDRs, in HCDR3-only and HCDR123 scopes, would produce candidates whose AlphaFold2-predicted CDR geometry deviates no more from the 5NGV crystal than the native Fv does.

The run used the same Bimagrumab Fv (PDB 5NGV: chain H = VH 113 aa, chain L = VL 111 aa) and the ACVR2B reference construct (chain A fragment, UniProt Q13705 mature residues 25–117, 93 aa, verified 93/93) with CDR windows HCDR1 24:32, HCDR2 49:57 and HCDR3 95:103 (0-indexed). The native reference was the control: its predicted HCDR123 C-alpha RMSD of 0.4434 Å after whole-Fv superposition defined the bar a candidate had to clear. No chat or session record accompanies this run (model `discoveryrsi-27b`, session 20261112), so the hypothesis is reconstructed from the report.

## 2. Workflow planning — Correct (`classification: 1`, `regression: 8.0/10`)

**Score justification:** top-10 per scope by summed loss; one identical AF2 protocol

**Evidence & limitations:** Cited: [run configuration](../../../config/tasks/TASK-012/run_005_igdesign_legacy_08abe0a9448e.json), [workflow record](../../../runs/TASK-012/run_005_igdesign_legacy_08abe0a9448e/workflow.md), [input manifest](../../../runs/TASK-012/run_005_igdesign_legacy_08abe0a9448e/input_manifest.json), [run code (`build_bundle.py`)](../../../runs/TASK-012/run_005_igdesign_legacy_08abe0a9448e/code/build_bundle.py), [execution log (`agent_scientist_log.md`)](../../../runs/TASK-012/run_005_igdesign_legacy_08abe0a9448e/logs/agent_scientist_log.md). Limitations: All primary stage artifacts are present in the repository.

Two IgDesign scopes at 100 samples each, top 10 per scope by summed cross-entropy loss, then one AlphaFold2-Multimer v3 protocol for reference and all 20 candidates.

IgDesign (ACVR2B-holdout checkpoint with ProteinMPNN) generated 100 samples per scope under reference-backbone conditioning (VH backbone + VL + ACVR2B antigen) at T = 0.5, preserving the light chain and all framework and protected VH residues. Sequence checks verified the CDR edit mask and native recovery; deduplication retained 44 (HCDR3-only) and 89 (HCDR123) unique candidates and the top 10 per scope by summed independent cross-entropy loss went forward as T12-C001…C020. AlphaFold2-Multimer v3 (Boltzmann Multimer_Structure_Prediction, rank-1 model) predicted the native reference and all 20 candidates identically: C-alpha atoms, whole-Fv (224 C-alpha) Kabsch superposition onto 5NGV, regional RMSD for HCDR1/2/3/123 (VH) and Fv (VH+VL).

## 3. Workflow execution — Successful (`classification: 1`, `regression: 6.5/10`)

**Score justification:** no job IDs or incidents; log is retrospective summary only

**Evidence & limitations:** Cited: [provenance record](provenance.json), [execution log (`agent_scientist_log.md`)](../../../runs/TASK-012/run_005_igdesign_legacy_08abe0a9448e/logs/agent_scientist_log.md), [execution log (`execution_summary.md`)](../../../runs/TASK-012/run_005_igdesign_legacy_08abe0a9448e/logs/execution_summary.md), [run code (`build_bundle.py`)](../../../runs/TASK-012/run_005_igdesign_legacy_08abe0a9448e/code/build_bundle.py), [result package report](REPORT.md). Limitations: All primary stage artifacts are present in the repository.

200 IgDesign samples were reduced to 133 unique candidates and 20 were modelled; the harness self-test and the native reference were scored in the same pass.

The recorded step table lists input verification by PDB parsing and UniProt alignment, the two 100-sample IgDesign pools (44 and 89 unique), position-aligned per-CDR AAR, top-10-per-scope selection, and 21 AlphaFold2-Multimer v3 predictions (native + 20). Wall-clock times were not reconstructed. No job IDs, gate failures or incidents are recorded in the execution summary; the log is a retrospective summary compiled from the saved inputs, output tables and predicted structures. The results folder retains the top five candidates by HCDR123 scRMSD (T12-C008, C007, C001, C011, C017), with the complete twenty-candidate run archived elsewhere in the workspace.

## 4. Outcome — Accepted (`classification: 1`, `regression: 7.0/10`)

**Score justification:** 17/20 matched or beat native bar; chat unverified

**Evidence & limitations:** Cited: [result package report](REPORT.md), [scientific report](scientific_report.md), [provenance record](provenance.json), [shortlist](shortlist.csv), [candidates table](candidates.csv), [metrics table](metrics.csv), [benchmark comparison (`agent_scientist_vs_reference.md`)](../../../benchmark/evaluation/TASK-012/comparisons/agent_scientist_vs_reference.md). Limitations: All primary stage artifacts are present in the repository.

17 of 20 candidates matched or beat the native HCDR123 RMSD of 0.4434 Å; T12-C008 led at 0.3803 Å (HCDR3 ARGGWFDY→ARGSEFDY) and T12-C011 was the best three-CDR redesign at 0.3879 Å.

HCDR3-only HCDR3 AAR was 0.875 (1-shot), 0.875 (best-of-100) and 0.750 (mean); HCDR123 best-of-100 AAR was HCDR1 1.000, HCDR2 0.875, HCDR3 1.000 (means 0.897/0.703/0.757). HCDR123 scRMSD: T12-C008 0.3803 (Δ −0.0631 Å), T12-C007 0.3805, T12-C001 0.3849, T12-C011 0.3879, T12-C017 0.3883. Fv scRMSD spanned 1.13–1.24 Å against the native 1.2140 Å, so the VH/VL assembly was essentially unperturbed by the CDR edits. The released ABB2/ABB3/ABB3-LM/ESMFold rows were kept side-by-side in `benchmark_comparison.csv` as a different-predictor context, not a like-for-like comparison. Run status `completed`; no affinity was measured.

## Supporting repository evidence

- [Task definition](../../../tasks/TASK-012-acvr2b-igdesign-cdr-redesign/task.md)
- [Benchmark definition](../../../benchmark/definitions/TASK-012/reference.md)
- [Run configuration](../../../config/tasks/TASK-012/run_005_igdesign_legacy_08abe0a9448e.json)
- [Workflow record](../../../runs/TASK-012/run_005_igdesign_legacy_08abe0a9448e/workflow.md)
- [Input manifest](../../../runs/TASK-012/run_005_igdesign_legacy_08abe0a9448e/input_manifest.json)
- [Execution log (`agent_scientist_log.md`)](../../../runs/TASK-012/run_005_igdesign_legacy_08abe0a9448e/logs/agent_scientist_log.md)
- [Execution log (`execution_summary.md`)](../../../runs/TASK-012/run_005_igdesign_legacy_08abe0a9448e/logs/execution_summary.md)
- [Run code (`build_bundle.py`)](../../../runs/TASK-012/run_005_igdesign_legacy_08abe0a9448e/code/build_bundle.py)
- [Run code (`build_task12_results.py`)](../../../runs/TASK-012/run_005_igdesign_legacy_08abe0a9448e/code/build_task12_results.py)
- [Run code (`compute_aar.py`)](../../../runs/TASK-012/run_005_igdesign_legacy_08abe0a9448e/code/compute_aar.py)
- [Run code (`compute_fv_rmsd.py`)](../../../runs/TASK-012/run_005_igdesign_legacy_08abe0a9448e/code/compute_fv_rmsd.py)
- [Run code (`extract_seqs.py`)](../../../runs/TASK-012/run_005_igdesign_legacy_08abe0a9448e/code/extract_seqs.py)
- [Run code (`make_bm_task12_figs.py`)](../../../runs/TASK-012/run_005_igdesign_legacy_08abe0a9448e/code/make_bm_task12_figs.py)
- [Result package report](REPORT.md)
- [Scientific report](scientific_report.md)
- [Provenance record](provenance.json)
- [Shortlist](shortlist.csv)
- [Candidates table](candidates.csv)
- [Metrics table](metrics.csv)
- [Benchmark comparison](benchmark_comparison.csv)
- [Archived run metadata](run.json)
- [Task benchmark comparison (`agent_scientist_vs_reference.md`)](../../../benchmark/evaluation/TASK-012/comparisons/agent_scientist_vs_reference.md)
- [Task benchmark comparison (`agent_scientist_vs_specialist.md`)](../../../benchmark/evaluation/TASK-012/comparisons/agent_scientist_vs_specialist.md)
- [Task benchmark comparison (`specialist_vs_reference.md`)](../../../benchmark/evaluation/TASK-012/comparisons/specialist_vs_reference.md)
