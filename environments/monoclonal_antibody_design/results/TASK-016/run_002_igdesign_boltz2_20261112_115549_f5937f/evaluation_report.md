# Evaluation report — TASK-016 / run_002_igdesign_boltz2_20261112_115549_f5937f

- **Task ID:** `TASK-016` (`task_016_tslp_igdesign_cdr_redesign`)
- **Run ID:** `run_002_igdesign_boltz2_20261112_115549_f5937f`
- **Machine-readable record:** [`evaluation.json`](evaluation.json)
- **Evaluation method:** `AI` (rubric-grounded AI scoring from archived repository evidence)
- **Evaluator:** `Nagajyothi12345`
- **Evaluation status:** `completed` — means all four stages were assessed from available repository evidence (no `null` stage scores), **even when the underlying scientific execution was `partial` or failed**. It does **not** imply that the underlying scientific run completed successfully.
- **Underlying run execution status:** `partial` (from [`provenance.json`](provenance.json); record kind: `native_chat_archive`)

## Score summary

| Stage | Classification | Label | Regression (0–10) | Score justification |
|---|---:|---|---:|---|
| `hypothesis_generation` | 1 | Valid | 8.0 | testable reproduction framing vs released positive controls, native comparison |
| `workflow_planning` | 1 | Correct | 8.0 | fixed sampling, Kabsch scRMSD, ranking rule; no freeze manifest |
| `workflow_execution` | 1 | Successful | 8.0 | 44 structures scored; environment breakage recovered; 31/31 integrity checks |
| `outcome` | 0 | Rejected | 5.0 | status=partial; 'supported by the transcript rather than a gradeable results folder' |

## Run context

**Record 2**  Normal-agent chat evidence · normal agent.
**Verified session**  `task16` · `20261112_115549_f5937f`.
**Chat-to-result support**  Partial.

## 1. Hypothesis generation — Valid (`classification: 1`, `regression: 8.0/10`)

**Score justification:** testable reproduction framing vs released positive controls, native comparison

**Evidence & limitations:** Cited: [task definition](../../../tasks/TASK-016-tslp-igdesign-cdr-redesign/task.md), [benchmark definition](../../../benchmark/definitions/TASK-016/reference.md), [workflow record](../../../runs/TASK-016/run_002_igdesign_boltz2_20261112_115549_f5937f/workflow.md), [execution log (`agent_scientist_log.md`)](../../../runs/TASK-016/run_002_igdesign_boltz2_20261112_115549_f5937f/logs/agent_scientist_log.md), [result package report](REPORT.md). Limitations: All primary stage artifacts are present in the repository.

Genuine open-source IgDesign, run locally on an RTX 3090 against the 5J13 tezepelumab–TSLP complex, could reproduce the released IgDesign benchmark's scRMSD positive-control rows well enough to justify ranking redesigned HCDR candidates against the native.

The 12 November normal session set out to run the real AbSciBio/igdesign code (commit 70431eef) rather than a platform substitute, because the released CSV's AAR and scRMSD metrics are defined on IgDesign itself. It chose PDB 5J13 as the reference complex after the repo supplied only example PDBs (1n8z, 5ngv) and a CDR-only CSV, and framed the test as masked native reconstruction of tezepelumab HCDR3-only and HCDR123 with framework, VL and TSLP untouched, followed by folding of the best candidates with ESMFold, ABodyBuilder2, ABodyBuilder3 and ABB3-LM and comparing scRMSD to the released positive-control values.

## 2. Workflow planning — Correct (`classification: 1`, `regression: 8.0/10`)

**Score justification:** fixed sampling, Kabsch scRMSD, ranking rule; no freeze manifest

**Evidence & limitations:** Cited: [run configuration](../../../config/tasks/TASK-016/run_002_igdesign_boltz2_20261112_115549_f5937f.json), [workflow record](../../../runs/TASK-016/run_002_igdesign_boltz2_20261112_115549_f5937f/workflow.md), [input manifest](../../../runs/TASK-016/run_002_igdesign_boltz2_20261112_115549_f5937f/input_manifest.json), [run code (`inline_native_recipes/message_11244_call_0_recipe_0.py`)](../../../runs/TASK-016/run_002_igdesign_boltz2_20261112_115549_f5937f/code/inline_native_recipes/message_11244_call_0_recipe_0.py), [execution log (`agent_scientist_log.md`)](../../../runs/TASK-016/run_002_igdesign_boltz2_20261112_115549_f5937f/logs/agent_scientist_log.md). Limitations: All primary stage artifacts are present in the repository.

A bespoke conda `igdesign` environment matching the upstream `environment.yml` (torch 2.0.1+cu118, lightning 2.0.9), a `run_igdesign.py` driver with 10×10×1 sampling per scope, a `compute_aar.py` with 1-shot and best-of-100 definitions, an 11-member Fv shortlist, and local scRMSD via Kabsch over 230 Fv CA atoms.

The agent decided to generate exactly 100 samples per scope (10 decoding orders × 10 ProteinMPNN × 1 LM) so that best-of-100 was taken over a true 100-sample pool, plus a separate 1-shot run. HCDR positions were derived from IgDesign's own ANARCI-based crop of the variable domain (HCDR1 25–32, HCDR2 50–57, HCDR3 96–110 zero-based in the 122-aa VH). For structure, it identified ABB2 with ImmuneBuilder (Zenodo weights) and ABB3/ABB3-LM with the public `abodybuilder3` repository and checkpoints, and declared a Kabsch superposition over all Fv CA atoms with per-region RMSD in VH sequence coordinates. Ranking was set to mean HCDR123 scRMSD across the four predictors with CE and AAR as separate columns.

## 3. Workflow execution — Successful (`classification: 1`, `regression: 8.0/10`)

**Score justification:** 44 structures scored; environment breakage recovered; 31/31 integrity checks

**Evidence & limitations:** Cited: [provenance record](provenance.json), [execution log (`agent_scientist_log.md`)](../../../runs/TASK-016/run_002_igdesign_boltz2_20261112_115549_f5937f/logs/agent_scientist_log.md), [execution log (`execution_summary.md`)](../../../runs/TASK-016/run_002_igdesign_boltz2_20261112_115549_f5937f/logs/execution_summary.md), [run code (`inline_native_recipes/message_11244_call_0_recipe_0.py`)](../../../runs/TASK-016/run_002_igdesign_boltz2_20261112_115549_f5937f/code/inline_native_recipes/message_11244_call_0_recipe_0.py), [result package report](REPORT.md). Limitations: underlying run `execution_status` is `partial` in `provenance.json`.

Two IgDesign runs of 100 samples each completed on 5J13 (seed 0, temperatures 0.5/0.5, antigen and light chain conditioned), followed by a shortlist of 11 Fv pairs (native plus 5 per scope). ESMFold installation initially broke the environment by upgrading torch to 2.15.0 and a git clone of esmfold failed on authentication; the agent recovered by using the available `esmfold_3B_v0` weights. ABB3's `inference.py` was built for validation datasets and had to be adapted to arbitrary sequences.

All 44 structures (11 sequences × ESMFold, ABB2, ABB3, ABB3-LM with official weights) were produced and scored. The native control reproduced the released ordering ABB2 < ABB3 < ABB3-LM < ESMFold on Fv scRMSD exactly, with ESMFold HCDR3/HCDR123/Fv within 0.04 Å and ABB3 Fv within 0.02 Å of the published values; ABB2 HCDR3 deviated because refinement was skipped. Two Boltzmann-side attempts to use platform structure prediction were not needed; the run closed with 31/31 integrity checks passed.

## 4. Outcome — Rejected (`classification: 0`, `regression: 5.0/10`)

**Score justification:** status=partial; 'supported by the transcript rather than a gradeable results folder'

**Evidence & limitations:** Cited: [result package report](REPORT.md), [provenance record](provenance.json), [benchmark comparison (`specialist_vs_reference.md`)](../../../benchmark/evaluation/TASK-016/comparisons/specialist_vs_reference.md). Limitations: no `scientific_report.md` retained in this run directory; no structured candidate/metric CSV tables (`shortlist.csv`, `candidates.csv`, `metrics.csv`) retained in this run directory.

HCDR123 1-shot mean AAR 0.717 (HCDR1 0.750, HCDR2 1.000, HCDR3 0.400) and best-of-100 per-CDR maxima 0.875/1.000/0.600; HCDR3-only 1-shot 0.533 and best-of-100 0.667. Rank-1 hcdr3_05 reached mean HCDR123 scRMSD 1.901 Å and rank-2 hcdr123_02 1.929 Å, both below the native control's 2.274 Å.

The released CSV carries no AAR reference, so the AAR values are new measurements rather than reproductions. Several redesigned candidates (hcdr123_02, hcdr123_01, hcdr3_01) folded with lower HCDR3 scRMSD than the reference's own ESMFold prediction. The record's `record_kind` is `native_chat_archive` with `evidence_type=execution_record_archive` and `status=partial` (`original_status=cli_close`): the checkout holds the conversation archive and the packaged run under a separate task run, but no independent normal-agent result bundle is attached to this run ID, so the scientific endpoint is supported by the transcript rather than by a gradeable results folder here.

## Supporting repository evidence

- [Task definition](../../../tasks/TASK-016-tslp-igdesign-cdr-redesign/task.md)
- [Benchmark definition](../../../benchmark/definitions/TASK-016/reference.md)
- [Run configuration](../../../config/tasks/TASK-016/run_002_igdesign_boltz2_20261112_115549_f5937f.json)
- [Workflow record](../../../runs/TASK-016/run_002_igdesign_boltz2_20261112_115549_f5937f/workflow.md)
- [Input manifest](../../../runs/TASK-016/run_002_igdesign_boltz2_20261112_115549_f5937f/input_manifest.json)
- [Execution log (`agent_scientist_log.md`)](../../../runs/TASK-016/run_002_igdesign_boltz2_20261112_115549_f5937f/logs/agent_scientist_log.md)
- [Execution log (`execution_summary.md`)](../../../runs/TASK-016/run_002_igdesign_boltz2_20261112_115549_f5937f/logs/execution_summary.md)
- [Run code (`inline_native_recipes/message_11244_call_0_recipe_0.py`)](../../../runs/TASK-016/run_002_igdesign_boltz2_20261112_115549_f5937f/code/inline_native_recipes/message_11244_call_0_recipe_0.py)
- [Run code (`inline_native_recipes/message_11268_call_0_recipe_0.py`)](../../../runs/TASK-016/run_002_igdesign_boltz2_20261112_115549_f5937f/code/inline_native_recipes/message_11268_call_0_recipe_0.py)
- [Run code (`inline_native_recipes/message_11272_call_0_recipe_0.py`)](../../../runs/TASK-016/run_002_igdesign_boltz2_20261112_115549_f5937f/code/inline_native_recipes/message_11272_call_0_recipe_0.py)
- [Run code (`inline_native_recipes/message_11309_call_0_recipe_0.py`)](../../../runs/TASK-016/run_002_igdesign_boltz2_20261112_115549_f5937f/code/inline_native_recipes/message_11309_call_0_recipe_0.py)
- [Run code (`inline_native_recipes/message_11376_call_0_recipe_0.py`)](../../../runs/TASK-016/run_002_igdesign_boltz2_20261112_115549_f5937f/code/inline_native_recipes/message_11376_call_0_recipe_0.py)
- [Run code (`inline_native_recipes/message_11390_call_0_recipe_0.py`)](../../../runs/TASK-016/run_002_igdesign_boltz2_20261112_115549_f5937f/code/inline_native_recipes/message_11390_call_0_recipe_0.py)
- [Result package report](REPORT.md)
- [Provenance record](provenance.json)
- [Task benchmark comparison (`specialist_vs_reference.md`)](../../../benchmark/evaluation/TASK-016/comparisons/specialist_vs_reference.md)
