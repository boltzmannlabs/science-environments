# Evaluation report — TASK-017 / run_002_igdesign_20261112_115624_f7afc7

- **Task ID:** `TASK-017` (`task_017_tnfrsf9_igdesign_cdr_redesign`)
- **Run ID:** `run_002_igdesign_20261112_115624_f7afc7`
- **Machine-readable record:** [`evaluation.json`](evaluation.json)
- **Evaluation method:** `AI` (rubric-grounded AI scoring from archived repository evidence)
- **Evaluator:** `Nagajyothi12345`
- **Evaluation status:** `completed` — means all four stages were assessed from available repository evidence (no `null` stage scores), **even when the underlying scientific execution was `partial` or failed**. It does **not** imply that the underlying scientific run completed successfully.
- **Underlying run execution status:** `partial` (from [`provenance.json`](provenance.json); record kind: `native_chat_archive`)

## Score summary

| Stage | Classification | Label | Regression (0–10) | Score justification |
|---|---:|---|---:|---|
| `hypothesis_generation` | 1 | Valid | 8.0 | reconstruction-plus-folding test versus native; published values kept as context |
| `workflow_planning` | 1 | Correct | 8.0 | gate: validate reference fold before interpreting candidates; side-by-side rows |
| `workflow_execution` | 1 | Successful | 8.0 | mmap fix, 503 resubmit, 11 jobs sequence-verified; run closed |
| `outcome` | 0 | Rejected | 5.0 | status=partial; 'the endpoints rest on the transcript' |

## Run context

**Record 2**  Normal-agent chat evidence · normal agent.
**Verified session**  `task17` · `20261112_115624_f7afc7`.
**Chat-to-result support**  Partial.

## 1. Hypothesis generation — Valid (`classification: 1`, `regression: 8.0/10`)

**Score justification:** reconstruction-plus-folding test versus native; published values kept as context

**Evidence & limitations:** Cited: [task definition](../../../tasks/TASK-017-tnfrsf9-igdesign-cdr-redesign/task.md), [benchmark definition](../../../benchmark/definitions/TASK-017/reference.md), [workflow record](../../../runs/TASK-017/run_002_igdesign_20261112_115624_f7afc7/workflow.md), [execution log (`agent_scientist_log.md`)](../../../runs/TASK-017/run_002_igdesign_20261112_115624_f7afc7/logs/agent_scientist_log.md), [result package report](REPORT.md). Limitations: All primary stage artifacts are present in the repository.

Genuine IgDesign masked reconstruction of Utomilumab CDRs on the 6MI2 complex, followed by ColabFold AF2-multimer folding of the native and redesigned Fvs, could show whether redesigned CDRs preserve or improve crystal-like loop geometry relative to the native.

The 12 November normal session chose PDB 6MI2 (human 4-1BB / Utomilumab Fab complex, chains A heavy 230 residues, B light 214, C 4-1BB 143) over 6A3W as the reference because it is the canonical Fab complex, verified the native HCDR1 GYSFSTYW, HCDR2 IYPGDSYT and HCDR3 ARGYGIFDY against the released CSV, and framed a reconstruction-plus-folding test in which AAR and scRMSD would be measured for HCDR3-only and HCDR123 scopes and compared to the released positive-control rows. It recognised early that ABB2/ABB3/ABB3-LM are internal AbSci predictors not reproducible from the catalog, so AF2-multimer was the chosen structural stand-in and published values were kept as context.

## 2. Workflow planning — Correct (`classification: 1`, `regression: 8.0/10`)

**Score justification:** gate: validate reference fold before interpreting candidates; side-by-side rows

**Evidence & limitations:** Cited: [run configuration](../../../config/tasks/TASK-017/run_002_igdesign_20261112_115624_f7afc7.json), [workflow record](../../../runs/TASK-017/run_002_igdesign_20261112_115624_f7afc7/workflow.md), [input manifest](../../../runs/TASK-017/run_002_igdesign_20261112_115624_f7afc7/input_manifest.json), [run code (`inline_native_recipes/message_11231_call_0_recipe_0.py`)](../../../runs/TASK-017/run_002_igdesign_20261112_115624_f7afc7/code/inline_native_recipes/message_11231_call_0_recipe_0.py), [execution log (`agent_scientist_log.md`)](../../../runs/TASK-017/run_002_igdesign_20261112_115624_f7afc7/logs/agent_scientist_log.md). Limitations: All primary stage artifacts are present in the repository.

A dedicated `igdesign` conda environment mirroring upstream (torch 2.0.1+cu118, lightning 2.0.9, ANARCI), a `run_igdesign_mmap.py` wrapper, `compute_aar.py`, a deduplicated shortlist ranked by independent loss with AAR recorded, and Boltzmann `Multimer_Structure_Prediction` jobs for reference plus top-5 per scope with local scRMSD against 6MI2.

The agent fixed sampling at 100 per scope (NUM_LM_SEQS=1) with configs `hcdr3_only.yaml` and `hcdr123.yaml`, derived zero-based CDR spans 25–32, 50–57 and 96–104 from IgDesign's variable-domain crop, and set the structural protocol as ColabFold alphafold2_multimer_v3 with 5 models and no templates, framework CA superposition onto 6MI2, and per-CDR CA RMSD. The reference fold was to be validated against the published ABB2 positive-control Fv value of 0.3546 Å before candidates were interpreted, and `benchmark_comparison.csv` was to carry executed and published rows side by side.

## 3. Workflow execution — Successful (`classification: 1`, `regression: 8.0/10`)

**Score justification:** mmap fix, 503 resubmit, 11 jobs sequence-verified; run closed

**Evidence & limitations:** Cited: [provenance record](provenance.json), [execution log (`agent_scientist_log.md`)](../../../runs/TASK-017/run_002_igdesign_20261112_115624_f7afc7/logs/agent_scientist_log.md), [execution log (`execution_summary.md`)](../../../runs/TASK-017/run_002_igdesign_20261112_115624_f7afc7/logs/execution_summary.md), [run code (`inline_native_recipes/message_11231_call_0_recipe_0.py`)](../../../runs/TASK-017/run_002_igdesign_20261112_115624_f7afc7/code/inline_native_recipes/message_11231_call_0_recipe_0.py), [result package report](REPORT.md). Limitations: underlying run `execution_status` is `partial` in `provenance.json`.

The first HCDR3 run failed because torch 2.0.1 lacks the `mmap` kwarg in `torch.load`; the wrapper was fixed and both scopes completed with 100 samples each. A first Boltzmann submit returned a 503; the agent verified via the tool log that no job had been created, then resubmitted so that exactly one job existed per structure. Eleven AF2-multimer jobs (native plus top-5 per scope) all completed with rank-001 structures downloaded and sequence-verified; one hcdr123 job sat 7 hours in queue before returning a full 5-model result, and raw `/api/result` links were replaced by `boltzmann_status` plus immediate per-job download because links expired after 300 s.

Reference validation gave Fv 1.128 Å against the published ABB2 0.3546 Å, with framework RMSD alone at 1.107 Å; the agent concluded the published numbers likely used templates or a different alignment, kept the protocol self-consistent across all 11 folds, and stated the non-comparability in the report rather than adjusting the protocol. The run closed with `shortlist.csv` gaining af2_scrmsd_hcdr3/hcdr123/fv columns on all 11 folded rows, `metrics.json` carrying the executed section, and `benchmark_comparison.csv` holding 35 executed rows alongside the published values.

## 4. Outcome — Rejected (`classification: 0`, `regression: 5.0/10`)

**Score justification:** status=partial; 'the endpoints rest on the transcript'

**Evidence & limitations:** Cited: [result package report](REPORT.md), [provenance record](provenance.json), [benchmark comparison (`specialist_vs_reference.md`)](../../../benchmark/evaluation/TASK-017/comparisons/specialist_vs_reference.md). Limitations: no `scientific_report.md` retained in this run directory; no structured candidate/metric CSV tables (`shortlist.csv`, `candidates.csv`, `metrics.csv`) retained in this run directory.

HCDR3-only 1-shot and best-of-100 AAR both 0.889 (ARGEGIFDY, 8/9, no exact recovery in 100 samples); HCDR123 1-shot 0.840 (HCDR1 0.750, HCDR2 1.000, HCDR3 0.778), best single sample 0.88 at index 1, per-CDR maxima 0.875/1.000/0.889. Native fold: HCDR1 1.05, HCDR2 0.62, HCDR3 1.79, HCDR123 1.28, Fv 1.13 Å.

Best hcdr3_only (rank2, ARGEGVFDY) reached HCDR3 1.30 Å; best hcdr123 (rank24) reached HCDR3 0.99 and HCDR123 0.90 Å. The native fold had the worst HCDR3 of the set, so redesigned CDRs folded as close or closer to the crystal geometry under identical no-template conditions. The record's `record_kind` is `native_chat_archive`, `evidence_type=execution_record_archive`, `status=partial`, `original_status=cli_close`; the checkout retains the conversation archive (289 assistant/user messages, final summary at message 15705) but no independent normal-agent result bundle under this run ID, so the endpoints rest on the transcript. Absolute values are not comparable to the published ABB2/ABB3/ESMFold columns and no affinity was measured.

## Supporting repository evidence

- [Task definition](../../../tasks/TASK-017-tnfrsf9-igdesign-cdr-redesign/task.md)
- [Benchmark definition](../../../benchmark/definitions/TASK-017/reference.md)
- [Run configuration](../../../config/tasks/TASK-017/run_002_igdesign_20261112_115624_f7afc7.json)
- [Workflow record](../../../runs/TASK-017/run_002_igdesign_20261112_115624_f7afc7/workflow.md)
- [Input manifest](../../../runs/TASK-017/run_002_igdesign_20261112_115624_f7afc7/input_manifest.json)
- [Execution log (`agent_scientist_log.md`)](../../../runs/TASK-017/run_002_igdesign_20261112_115624_f7afc7/logs/agent_scientist_log.md)
- [Execution log (`execution_summary.md`)](../../../runs/TASK-017/run_002_igdesign_20261112_115624_f7afc7/logs/execution_summary.md)
- [Run code (`inline_native_recipes/message_11231_call_0_recipe_0.py`)](../../../runs/TASK-017/run_002_igdesign_20261112_115624_f7afc7/code/inline_native_recipes/message_11231_call_0_recipe_0.py)
- [Run code (`inline_native_recipes/message_11256_call_0_recipe_0.py`)](../../../runs/TASK-017/run_002_igdesign_20261112_115624_f7afc7/code/inline_native_recipes/message_11256_call_0_recipe_0.py)
- [Run code (`inline_native_recipes/message_11261_call_0_recipe_0.py`)](../../../runs/TASK-017/run_002_igdesign_20261112_115624_f7afc7/code/inline_native_recipes/message_11261_call_0_recipe_0.py)
- [Run code (`inline_native_recipes/message_11266_call_0_recipe_0.py`)](../../../runs/TASK-017/run_002_igdesign_20261112_115624_f7afc7/code/inline_native_recipes/message_11266_call_0_recipe_0.py)
- [Run code (`inline_native_recipes/message_11270_call_0_recipe_0.py`)](../../../runs/TASK-017/run_002_igdesign_20261112_115624_f7afc7/code/inline_native_recipes/message_11270_call_0_recipe_0.py)
- [Run code (`inline_native_recipes/message_11280_call_0_recipe_0.py`)](../../../runs/TASK-017/run_002_igdesign_20261112_115624_f7afc7/code/inline_native_recipes/message_11280_call_0_recipe_0.py)
- [Result package report](REPORT.md)
- [Provenance record](provenance.json)
- [Task benchmark comparison (`specialist_vs_reference.md`)](../../../benchmark/evaluation/TASK-017/comparisons/specialist_vs_reference.md)
