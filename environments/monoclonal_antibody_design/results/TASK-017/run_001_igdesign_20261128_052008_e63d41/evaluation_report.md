# Evaluation report — TASK-017 / run_001_igdesign_20261128_052008_e63d41

- **Task ID:** `TASK-017` (`task_017_tnfrsf9_igdesign_cdr_redesign`)
- **Run ID:** `run_001_igdesign_20261128_052008_e63d41`
- **Machine-readable record:** [`evaluation.json`](evaluation.json)
- **Evaluation method:** `AI` (rubric-grounded AI scoring from archived repository evidence)
- **Evaluator:** `Nagajyothi12345`
- **Evaluation status:** `completed` — means all four stages were assessed from available repository evidence (no `null` stage scores), **even when the underlying scientific execution was `partial` or failed**. It does **not** imply that the underlying scientific run completed successfully.
- **Underlying run execution status:** `completed` (from [`provenance.json`](provenance.json); record kind: `scientific_execution_archive`)

## Score summary

| Stage | Classification | Label | Regression (0–10) | Score justification |
|---|---:|---|---:|---|
| `hypothesis_generation` | 1 | Valid | 9.0 | native control folded under same protocol; 'at least as well' |
| `workflow_planning` | 1 | Correct | 9.0 | frozen manifest, declared 1-shot/best-of-100 definitions, five-file bundle, hashes |
| `workflow_execution` | 1 | Successful | 8.0 | blocked stages rerun manually; mislabelled job relabelled; hcdr123 rank1 UNAVAILABLE |
| `outcome` | 1 | Accepted | 8.0 | candidates closer than native own-protocol; comparability and affinity limits stated |

## Run context

**Record 1**  Authoritative specialist result · specialist.
**Verified session**  `task17_subagent` · `20261128_052008_e63d41`.
**Chat-to-result support**  Yes · record 3.

## 1. Hypothesis generation — Valid (`classification: 1`, `regression: 9.0/10`)

**Score justification:** native control folded under same protocol; 'at least as well'

**Evidence & limitations:** Cited: [task definition](../../../tasks/TASK-017-tnfrsf9-igdesign-cdr-redesign/task.md), [benchmark definition](../../../benchmark/definitions/TASK-017/reference.md), [workflow record](../../../runs/TASK-017/run_001_igdesign_20261128_052008_e63d41/workflow.md), [execution log (`agent_scientist_log.md`)](../../../runs/TASK-017/run_001_igdesign_20261128_052008_e63d41/logs/agent_scientist_log.md), [scientific report](scientific_report.md). Limitations: All primary stage artifacts are present in the repository.

Utomilumab HCDR variants sampled by IgDesign on the 6MI2 crystal Fv, folded with a template-free AF2-multimer protocol, could reach HCDR3/HCDR123 geometry as close to the 6MI2 crystal as the identically folded native control.

The specialist session (`antibody-specialist-v2` root `sa-0-16b9d074`, original execution `run_001_subagent_20261128T051639Z`) tested whether masked native reconstruction of Utomilumab heavy CDRs conditioned on the 6MI2 4-1BB complex (chains A heavy, B light, C antigen) would produce HCDR3-only and HCDR123 variants whose antigen-free paired Fv, predicted by ColabFold AF2-multimer v3 without templates, superposes onto the 6MI2 crystal Fv at least as well as the native sequence folded under the same protocol. Because ABB2, ABB3, ABB3-LM and ESMFold are internal AbSci predictors not available in the Boltzmann catalog, the released positive-control rows were carried as transcribed context only, and the comparison was framed as within-fold-set against the native control.

## 2. Workflow planning — Correct (`classification: 1`, `regression: 9.0/10`)

**Score justification:** frozen manifest, declared 1-shot/best-of-100 definitions, five-file bundle, hashes

**Evidence & limitations:** Cited: [run configuration](../../../config/tasks/TASK-017/run_001_igdesign_20261128_052008_e63d41.json), [workflow record](../../../runs/TASK-017/run_001_igdesign_20261128_052008_e63d41/workflow.md), [input manifest](../../../runs/TASK-017/run_001_igdesign_20261128_052008_e63d41/input_manifest.json), [run code (`original/code/build_bundle.py`)](../../../runs/TASK-017/run_001_igdesign_20261128_052008_e63d41/code/original/code/build_bundle.py), [execution log (`agent_scientist_log.md`)](../../../runs/TASK-017/run_001_igdesign_20261128_052008_e63d41/logs/agent_scientist_log.md). Limitations: All primary stage artifacts are present in the repository.

A wf_hcdr3_only/wf_hcdr123 staged chain (PREP → GEN_HCDR3 / GEN_HCDR123 → EVAL_AAR → BUNDLE) with the structural track registered separately, and a frozen stage manifest recording sampling, masks and the declared 1-shot and best-of-100 definitions.

Both scopes were fixed at 10 decoding orders × 10 ProteinMPNN × 1 LM = 100 samples, seed 0, temperatures 0.5/0.5, `independent_loss` true, fp16 on the RTX 3090 under the shared GPU lock, VL preserved (`predict_light_chain=false`) and antigen-conditioned. HCDR positions were taken from IgDesign's ANARCI crop of the variable domain (HCDR1 25–32, HCDR2 50–57, HCDR3 96–104 zero-based; native HCDR1 GYSFSTYW, HCDR2 IYPGDSYT, HCDR3 ARGYGIFDY). AAR was to be computed by `code/compute_aar.py` with 1-shot defined as sample index 0 and best-of-100 as the maximum over the pool, keeping separate rows and the native sequence in the evaluator. The structural plan used Boltzmann `Multimer_Structure_Prediction` (alphafold2_multimer_v3, 5 models, no templates, rank_001) on reference plus top-5 per scope, scRMSD by framework CA superposition, and a bundle of five files with per-candidate sequence hashes.

## 3. Workflow execution — Successful (`classification: 1`, `regression: 8.0/10`)

**Score justification:** blocked stages rerun manually; mislabelled job relabelled; hcdr123 rank1 UNAVAILABLE

**Evidence & limitations:** Cited: [provenance record](provenance.json), [execution log (`agent_scientist_log.md`)](../../../runs/TASK-017/run_001_igdesign_20261128_052008_e63d41/logs/agent_scientist_log.md), [execution log (`execution_summary.md`)](../../../runs/TASK-017/run_001_igdesign_20261128_052008_e63d41/logs/execution_summary.md), [run code (`original/code/build_bundle.py`)](../../../runs/TASK-017/run_001_igdesign_20261128_052008_e63d41/code/original/code/build_bundle.py), [result package report](REPORT.md). Limitations: All primary stage artifacts are present in the repository.

Three kinds of stage friction were recorded. GEN_HCDR3 and GEN_HCDR123 were blocked in the scheduler because it lacked an explicit `gpu_mb`, so the outputs were produced through a MAIN-approved local tool under the shared lock and re-registered as `GEN_HCDR3_manual` and `GEN_HCDR123_manual` (both completed). EVAL_AAR failed with return code 1 under the base interpreter and was re-run as `EVAL_AAR_manual`. Four BUNDLE attempts stayed blocked while structural attribution was corrected; `BUNDLE_final_docs` completed.

Generation produced 200 samples (100 per scope) giving 34 distinct HCDR3-only and 90 distinct HCDR123 CDR triples. Eleven AF2-multimer jobs were submitted for the native Fv plus the top candidates; one job was submitted with the hcdr3_only_rank3 sequence instead of hcdr123_rank1, and it was relabelled `hcdr3_only_rank3_replicate` from its actual folded sequence identity and reported as a genuine replicate, leaving hcdr123 rank1 as UNAVAILABLE. Every model was sequence-verified against the submitted design. The runner-compatibility amendment was recorded in `research/runner_compatibility_amendment.md` with no scientific setting changed, and a post-validation `monoclonal-evidence-reviewer-v2` review was renewed before closure.

## 4. Outcome — Accepted (`classification: 1`, `regression: 8.0/10`)

**Score justification:** candidates closer than native own-protocol; comparability and affinity limits stated

**Evidence & limitations:** Cited: [result package report](REPORT.md), [scientific report](scientific_report.md), [provenance record](provenance.json), [shortlist](shortlist.csv), [candidates table](candidates.csv), [metrics table](metrics.csv), [benchmark comparison (`specialist_vs_reference.md`)](../../../benchmark/evaluation/TASK-017/comparisons/specialist_vs_reference.md). Limitations: All primary stage artifacts are present in the repository.

HCDR3-only AAR 0.889 for both 1-shot and best-of-100 (ARGEGIFDY, 8/9); HCDR123 1-shot 0.840 (HCDR1 0.750, HCDR2 1.000, HCDR3 0.778) and best-of-100 per-CDR maxima 0.875/1.000/0.889. HCDR2 was recovered exactly in all 100 samples; HCDR3 never, with a consistent E-for-Y substitution at position 4.

Under the own AF2 protocol the native control folded at HCDR1 1.060, HCDR2 0.623, HCDR3 1.805, HCDR123 1.287 and Fv 1.138 Å. hcdr123 rank2 reached HCDR3 1.094, HCDR123 0.920 and Fv 1.076 Å, and hcdr123 rank3 HCDR3 1.109, HCDR123 0.952 and Fv 1.068 Å, both closer than the native control on every region; the best hcdr3_only candidate (rank2, ARGEGVFDY) reached HCDR3 1.296 Å. `benchmark_comparison.csv` holds 63 rows separating own-protocol values from the 20 transcribed released rows (ABB2 Fv 0.3546 Å, ABB3 0.4268, ABB3-LM 0.4578, ESMFold 1.1179), which are not comparable to the no-template folds. Status flags: `status=completed`, `original_status=completed_with_reported_limitations`, `evidence_type=computational_evaluation`, `lineage.reused_results=false`. Not established: matched reproduction of the four released predictors, absolute comparability to the published columns, and any affinity or function.

## Supporting repository evidence

- [Task definition](../../../tasks/TASK-017-tnfrsf9-igdesign-cdr-redesign/task.md)
- [Benchmark definition](../../../benchmark/definitions/TASK-017/reference.md)
- [Run configuration](../../../config/tasks/TASK-017/run_001_igdesign_20261128_052008_e63d41.json)
- [Workflow record](../../../runs/TASK-017/run_001_igdesign_20261128_052008_e63d41/workflow.md)
- [Input manifest](../../../runs/TASK-017/run_001_igdesign_20261128_052008_e63d41/input_manifest.json)
- [Execution log (`agent_scientist_log.md`)](../../../runs/TASK-017/run_001_igdesign_20261128_052008_e63d41/logs/agent_scientist_log.md)
- [Execution log (`execution_summary.md`)](../../../runs/TASK-017/run_001_igdesign_20261128_052008_e63d41/logs/execution_summary.md)
- [Run code (`original/code/build_bundle.py`)](../../../runs/TASK-017/run_001_igdesign_20261128_052008_e63d41/code/original/code/build_bundle.py)
- [Run code (`original/code/build_shortlist.py`)](../../../runs/TASK-017/run_001_igdesign_20261128_052008_e63d41/code/original/code/build_shortlist.py)
- [Run code (`original/code/compute_aar.py`)](../../../runs/TASK-017/run_001_igdesign_20261128_052008_e63d41/code/original/code/compute_aar.py)
- [Run code (`original/code/compute_scrmsd.py`)](../../../runs/TASK-017/run_001_igdesign_20261128_052008_e63d41/code/original/code/compute_scrmsd.py)
- [Run code (`original/code/compute_scrmsd_run.py`)](../../../runs/TASK-017/run_001_igdesign_20261128_052008_e63d41/code/original/code/compute_scrmsd_run.py)
- [Run code (`original/code/run_igdesign_mmap.py`)](../../../runs/TASK-017/run_001_igdesign_20261128_052008_e63d41/code/original/code/run_igdesign_mmap.py)
- [Result package report](REPORT.md)
- [Scientific report](scientific_report.md)
- [Provenance record](provenance.json)
- [Shortlist](shortlist.csv)
- [Candidates table](candidates.csv)
- [Metrics table](metrics.csv)
- [Benchmark comparison](benchmark_comparison.csv)
- [Archived run metadata](run.json)
- [Task benchmark comparison (`specialist_vs_reference.md`)](../../../benchmark/evaluation/TASK-017/comparisons/specialist_vs_reference.md)
