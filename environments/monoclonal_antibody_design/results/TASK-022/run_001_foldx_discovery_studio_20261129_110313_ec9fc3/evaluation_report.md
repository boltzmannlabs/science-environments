# Evaluation report — TASK-022 / run_001_foldx_discovery_studio_20261129_110313_ec9fc3

- **Task ID:** `TASK-022` (`task_022_abbind_antibody_binding_ddg_prediction`)
- **Run ID:** `run_001_foldx_discovery_studio_20261129_110313_ec9fc3`
- **Machine-readable record:** [`evaluation.json`](evaluation.json)
- **Evaluation method:** `AI` (rubric-grounded AI scoring from archived repository evidence)
- **Evaluator:** `Nagajyothi12345`
- **Evaluation status:** `completed` — means all four stages were assessed from available repository evidence (no `null` stage scores), **even when the underlying scientific execution was `partial` or failed**. It does **not** imply that the underlying scientific run completed successfully.
- **Underlying run execution status:** `completed` (from [`provenance.json`](provenance.json); record kind: `scientific_execution_archive`)

## Score summary

| Stage | Classification | Label | Regression (0–10) | Score justification |
|---|---:|---|---:|---|
| `hypothesis_generation` | 1 | Valid | 9.0 | pre-registered endpoints incl. strict-AUC transfer; archived route stated |
| `workflow_planning` | 1 | Correct | 9.0 | non-executable tools documented; plan_v2 frozen; exposure disclosed |
| `workflow_execution` | 1 | Successful | 9.0 | four tables joined, coverage honest, review recomputed <1e-15 |
| `outcome` | 1 | Accepted | 8.0 | per-method correlations; EP04 unavailable; 'fresh scoring remains unverified' |

## Run context

**Record 1**  Completed specialist archived-score assessment · specialist.
**Verified session**  `task22_subagent` · `20261129_110313_ec9fc3`.
**Chat-to-result support**  Yes.

## 1. Hypothesis generation — Valid (`classification: 1`, `regression: 9.0/10`)

**Score justification:** pre-registered endpoints incl. strict-AUC transfer; archived route stated

**Evidence & limitations:** Cited: [task definition](../../../tasks/TASK-022-abbind-antibody-binding-ddg-prediction/task.md), [benchmark definition](../../../benchmark/definitions/TASK-022/reference.md), [workflow record](../../../runs/TASK-022/run_001_foldx_discovery_studio_20261129_110313_ec9fc3/workflow.md), [execution log (`agent_scientist_log.md`)](../../../runs/TASK-022/run_001_foldx_discovery_studio_20261129_110313_ec9fc3/logs/agent_scientist_log.md), [scientific report](scientific_report.md). Limitations: All primary stage artifacts are present in the repository.

Would the AB-Bind repository's published predictor scores for the 38 trastuzumab–HER2 1N8Z variants correlate with the measured ΔΔG values on that subset, and would a strict |ΔΔG| > 1 kcal/mol classification transfer from the paper?

The specialist asked whether the FoldX, STATIUM, Rosetta and Discovery Studio scores archived with AB-Bind (sarahsirin/AB-Bind-Database at `f5af13df…`) reproduce experimental binding energy changes across the exact `#PDB = 1N8Z` records when joined to the experimental table with the sign retained (positive = weakened binding). The pre-registered endpoints were Pearson r, Spearman ρ, ROC-AUC on the improved/weakened classes and ROC-AUC on the paper's strict |ΔΔG| > 1 kcal/mol subset. The hypothesis was conditioned on fresh model execution being possible; when it was not, the archived-score route was the question actually tested.

## 2. Workflow planning — Correct (`classification: 1`, `regression: 9.0/10`)

**Score justification:** non-executable tools documented; plan_v2 frozen; exposure disclosed

**Evidence & limitations:** Cited: [run configuration](../../../config/tasks/TASK-022/run_001_foldx_discovery_studio_20261129_110313_ec9fc3.json), [workflow record](../../../runs/TASK-022/run_001_foldx_discovery_studio_20261129_110313_ec9fc3/workflow.md), [input manifest](../../../runs/TASK-022/run_001_foldx_discovery_studio_20261129_110313_ec9fc3/input_manifest.json), [execution log (`agent_scientist_log.md`)](../../../runs/TASK-022/run_001_foldx_discovery_studio_20261129_110313_ec9fc3/logs/agent_scientist_log.md). Limitations: no `runs/.../code/` scripts retained.

Proposed GearBind and Stability-Binding DDG first, found both non-executable for explicit substitutions, and fell back to a frozen archived-prediction plan with pre-declared endpoints and a disclosed label exposure.

The hierarchy (lead `sa-0-df23e1e4`, coordinator `sa-0-dcb884cd`) returned five genuine leaf research records: `sa-0-07d6fa13`, `sa-0-cff194bb`, `sa-0-6d78e85c`, `sa-0-efa8f1e7` and `sa-0-d1d59327`, including an `abbind_to_native_residue_map.json`, an antigen dossier for 1N8Z, a tool-scout handoff and a benchmark-analyst handoff. The reviewed portfolio proposed GearBind and Stability-Binding DDG. MAIN verified that the Boltzmann `stability-binding-ddg` wrapper randomizes residues at supplied positions rather than scoring the 38 specified substitutions, and that GearBind weights could be downloaded but its FoldX mutant structures could not be generated because the local FoldX 5.1 license had expired on 2025-12-31. A reuse-of-archived-scores route was then frozen in `plan_v2.json` (`task022_abbind_v2_manual_reuse_plan`, 2026-11-29T11:45:00Z) with one workflow `WF_reuse`, four endpoints EP01–EP04 and three stages `REUSE_prepared_inputs_v2`, `REUSE_calibrated_scores_v2`, `PACK_deliverables_v2`. The panel `AB-Bind_1N8Z_full_panel_v38_v1` (sha256 `a91f0826…`) fixed 38 records, 36 unique mutation strings, the two repeated strings `H:Y100aF` and `L:H91F`, the four multi-substitution records `AB1N8Z_0322–0325`, case normalization of insertion code `100a → 100A` per EV2-006, and a corrected shifted-heavy-site count of 8/14 per EV2-005. A disclosure file recorded that MAIN's terminal had displayed ddG values from a non-pinned local 34-row CSV before the freeze, so strict blinding of MAIN was excluded from the plan's claims.

## 3. Workflow execution — Successful (`classification: 1`, `regression: 9.0/10`)

**Score justification:** four tables joined, coverage honest, review recomputed <1e-15

**Evidence & limitations:** Cited: [provenance record](provenance.json), [execution log (`agent_scientist_log.md`)](../../../runs/TASK-022/run_001_foldx_discovery_studio_20261129_110313_ec9fc3/logs/agent_scientist_log.md), [execution log (`execution_summary.md`)](../../../runs/TASK-022/run_001_foldx_discovery_studio_20261129_110313_ec9fc3/logs/execution_summary.md), [result package report](REPORT.md). Limitations: All primary stage artifacts are present in the repository.

Joined four archived predictor tables to the 38-row panel, froze predictions at 11:50:00Z with no sign flip or calibration, and evaluated with labels joined once afterwards through three ledger-validated reuse stages.

FoldX and STATIUM covered all 38 rows (36 and 37 unique 1N8Z constructs joined to the repeated rows); Rosetta and Discovery Studio matched 32 rows each with 6 unscored and were never imputed. `raw_prediction_freeze.json` froze the four prediction files with per-file hashes at 2026-11-29T11:50:00Z under `no_sign_flip`, `no_calibration` and `identity_transform` all true, and recorded the provenance as published computational scores from `ABbind_compt_data.zip` (sha256 `0a9e71bf…`) rather than fresh inference. The original stages were `PREP_panel_freeze`, `SCORE_FoldX_archive`, `SCORE_STATIUM_archive`, `SCORE_Rosetta_archive`, `SCORE_DStudio_archive` and `EVAL_label_join` (scipy.stats + sklearn.metrics, seed 20261129); labels were joined only in `raw/evaluation_table.csv`. A clean ledger (`_ledger_v2`) then registered the validated bytes through `REUSE_prepared_inputs_v2`, `REUSE_calibrated_scores_v2` and `PACK_deliverables_v2` without recomputation, and the session log ends with the closeout reporting all seven required deliverables present. A new review chain (`antibody-specialist-v2` `sa-0-f159868c` → coordinator `sa-0-aee553a3` → `monoclonal-evidence-reviewer-v2` `sa-1-401e7e7b`, benchmark analyst `sa-0-f918c7a2`) recomputed all four metrics from the evaluation table to < 1e-15, verified 38/36/2/4 row accounting and EP04 undefined, recorded 26 findings with no consequential correction, and returned `accept_with_notes`.

## 4. Outcome — Accepted (`classification: 1`, `regression: 8.0/10`)

**Score justification:** per-method correlations; EP04 unavailable; 'fresh scoring remains unverified'

**Evidence & limitations:** Cited: [result package report](REPORT.md), [scientific report](scientific_report.md), [provenance record](provenance.json), [shortlist](shortlist.csv), [candidates table](candidates.csv), [metrics table](metrics.csv), [benchmark comparison (`specialist_vs_reference.md`)](../../../benchmark/evaluation/TASK-022/comparisons/specialist_vs_reference.md). Limitations: All primary stage artifacts are present in the repository.

On the 38 HER2 rows FoldX gave Pearson 0.379 and Spearman 0.375, Discovery Studio 0.509 / 0.486 on 32 rows, STATIUM and Rosetta were near zero, and the strict |ΔΔG| > 1 AUC was undefined because no variant improved binding.

FoldX reached Pearson 0.378757 (95% CI 0.0672 to 0.6230, p = 0.0190), Spearman 0.374788 (p = 0.0204) and ROC-AUC 0.686869 (11 improved / 27 weakened, bootstrap CI 0.4751 to 0.8754). Discovery Studio on its 32 covered rows gave Pearson 0.509189 (0.1951 to 0.7285, p = 0.0029), Spearman 0.486058 and AUC 0.679545. STATIUM gave Pearson −0.030392 and AUC 0.500 on 38 rows; Rosetta Pearson −0.007243 and Spearman 0.257704 on 32. Dedup sensitivity (one representative per mutation string) moved FoldX to 0.381474 and Discovery Studio to 0.504418. EP04 is `unavailable` for every method because the strict subset holds 0 improved and 12 weakened variants (9 for partial-coverage methods); no 0, 0.5 or copied paper AUC was substituted. The paper's FoldX r = 0.34 and AUC 0.81 / 0.87 / 0.88 are whole-AB-Bind aggregates over 527 mutants and are listed as `paper_reported` context. Predictor disagreement is preserved without a post-hoc winner, and six observed ddG = 8.0 rows were kept as exact values under the frozen protocol. `matched_reference_finding.json` carries `matched_reference_numeric_gain: false` and `confirmed_paper_equivalent_benchmark_win: false`; `base_vs_specialist.json` lists `base_runs: []`, status `no_packaged_base_agent_run` and `controlled_harness_superiority_established: false`. Fresh scoring of the 38 variants remains unverified.


**Table key.** 1 means the stage fully meets the task requirements. 0 means some requirement is unmet or unverified. The score table shows partial credit.

## Supporting repository evidence

- [Task definition](../../../tasks/TASK-022-abbind-antibody-binding-ddg-prediction/task.md)
- [Benchmark definition](../../../benchmark/definitions/TASK-022/reference.md)
- [Run configuration](../../../config/tasks/TASK-022/run_001_foldx_discovery_studio_20261129_110313_ec9fc3.json)
- [Workflow record](../../../runs/TASK-022/run_001_foldx_discovery_studio_20261129_110313_ec9fc3/workflow.md)
- [Input manifest](../../../runs/TASK-022/run_001_foldx_discovery_studio_20261129_110313_ec9fc3/input_manifest.json)
- [Execution log (`agent_scientist_log.md`)](../../../runs/TASK-022/run_001_foldx_discovery_studio_20261129_110313_ec9fc3/logs/agent_scientist_log.md)
- [Execution log (`execution_summary.md`)](../../../runs/TASK-022/run_001_foldx_discovery_studio_20261129_110313_ec9fc3/logs/execution_summary.md)
- [Result package report](REPORT.md)
- [Scientific report](scientific_report.md)
- [Provenance record](provenance.json)
- [Shortlist](shortlist.csv)
- [Candidates table](candidates.csv)
- [Metrics table](metrics.csv)
- [Benchmark comparison](benchmark_comparison.csv)
- [Archived run metadata](run.json)
- [Task benchmark comparison (`specialist_vs_reference.md`)](../../../benchmark/evaluation/TASK-022/comparisons/specialist_vs_reference.md)
