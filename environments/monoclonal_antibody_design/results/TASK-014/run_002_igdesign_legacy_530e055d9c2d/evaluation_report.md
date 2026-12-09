# Evaluation report — TASK-014 / run_002_igdesign_legacy_530e055d9c2d

- **Task ID:** `TASK-014` (`task_014_fxi_igdesign_cdr_redesign`)
- **Run ID:** `run_002_igdesign_legacy_530e055d9c2d`
- **Machine-readable record:** [`evaluation.json`](evaluation.json)
- **Evaluation status:** `completed` — indicates that all four evaluation stages were graded from preserved repository evidence (no `null` scores). This reflects **evaluation completion only** and does **not** imply that the underlying scientific run succeeded or completed.
- **Underlying run execution status:** `completed` (from [`provenance.json`](provenance.json); record kind: `scientific_execution_archive`)

## Score summary

| Stage | Classification | Label | Regression (0–10) | Score justification |
|---|---:|---|---:|---|
| `hypothesis_generation` | 1 | Valid | 8.0 | published IgDesign rates as target; scopes never pooled |
| `workflow_planning` | 1 | Correct | 8.5 | predeclared summed CE ranking; separate executions with own seeds |
| `workflow_execution` | 1 | Successful | 8.0 | echo 11/11; audit corrected three failures without touching inference |
| `outcome` | 1 | Accepted | 7.5 | at or better directionally only; predictors kept separate |

## Run context

**Record 2**  Separate reconstruction route · normal agent.
**Chat-to-result support**  Yes · record 5.

## 1. Hypothesis generation — Valid (`classification: 1`, `regression: 8.0/10`)

**Score justification:** published IgDesign rates as target; scopes never pooled

Benchmark-matched IgDesign masked native reconstruction of Osocimab HCDR3 and HCDR123, conditioned on the 6HHC backbone with full antigen and native VL, would recover the native CDRs at the published IgDesign rates under one-shot and best-of-100 budgets.

The second normal-agent branch asked what sequence recovery genuine IgDesign achieves on Osocimab when the editable positions are masked and resampled on the 6HHC Fv, and whether the best-recovered designs keep the predicted native Fv geometry under Boltz2. The task's reference method is IgDesign, so this lane was designated the benchmark-matched reconstruction; the native sequence was retained in the evaluator as the answer key, and the unmodified VH/VL was folded as the geometry control. The hypothesis was stated separately for the two scopes so that the 13-position HCDR3 and 29-position HCDR123 denominators are never pooled.

## 2. Workflow planning — Correct (`classification: 1`, `regression: 8.5/10`)

**Score justification:** predeclared summed CE ranking; separate executions with own seeds

Saved YAML configurations for four executions (HCDR3 and HCDR123 × 1-shot and 100-sample), released holdout checkpoints with a memory-safe loader for the 11.5 GB LM checkpoint, validity and dedup checks, position-aligned AAR, five designs per scope ranked by predeclared summed CE loss, and Boltz2 evaluation with sequence echo.

The agent verified the remapped 6HHC input (`6hhc_remap.pdb`: A=VL 213 residues 3–215, B=VH 214 residues 1–221, C=FXI 229 residues 388–623) against `metrics.json`, confirmed RAM of 13 GB was tight for the checkpoint load and relied on wrapper patches, and fixed one-shot and best-of-100 as separate executions with their own seeds. Candidate ranking used ascending summed cross-entropy loss over distinct sequences, and the structural step mirrored record 1 (Boltz2, framework Cα fit, native control) so the two routes are comparable within predictor.

## 3. Workflow execution — Successful (`classification: 1`, `regression: 8.0/10`)

**Score justification:** echo 11/11; audit corrected three failures without touching inference

Four IgDesign executions produced 202 samples (1 + 100 per scope), all mask-verified, 158 unique candidates. Boltz2 accepted 11 jobs (reference control plus top-5 per scope) with sequence echo 11/11 and an scRMSD self-check of 0.000.

Record 5's audit later corrected three failures without touching inference: a `original_config_sha256` that matched no preserved artifact was re-pointed to the authoritative `full_config.json` snapshot with a provenance note; machine-readable aliases in `run.json` (ten per-label model paths, `@results/structures/` for the 11 PDBs, `tool_details`, the v2 wrong-input archive) were made real and resolvable; and stale inventory hashes in `run_files.csv` and `saved_artifacts.csv` were recomputed, including the cascade after the audit entry was appended to the agent log. A 57/57 guide verification followed.

## 4. Outcome — Accepted (`classification: 1`, `regression: 7.5/10`)

**Score justification:** at or better directionally only; predictors kept separate

Designed-scope AAR 0.6923 (HCDR3 1-shot) and 0.8462 (best-of-100); 0.7241 (HCDR123 1-shot) and 0.7931 (best-of-100 overall, with HCDR1 0.750 / HCDR2 0.750 / HCDR3 0.846). Best candidate t014r002_hcdr3_best100_012 has HCDR3 deviation 1.3144 Å and Fv deviation 0.4382 Å from the predicted native Fv.

The agent noted these are at or better than the published ABB2 control levels directionally only, since Boltz2 is a different predictor and the values are kept separate in `benchmark_comparison.csv`. The s13 discrepancy raised during the audit was resolved and the task closed end-to-end in record 5. Not established: experimental affinity, and any comparison against the crystal structure rather than the predicted native.

## Supporting repository evidence

- [Task definition](../../../tasks/TASK-014-fxi-igdesign-cdr-redesign/task.md)
- [Benchmark definition](../../../benchmark/definitions/TASK-014/reference.md)
- [Run configuration](../../../config/tasks/TASK-014/run_002_igdesign_legacy_530e055d9c2d.json)
- [Workflow record](../../../runs/TASK-014/run_002_igdesign_legacy_530e055d9c2d/workflow.md)
- [Input manifest](../../../runs/TASK-014/run_002_igdesign_legacy_530e055d9c2d/input_manifest.json)
- [Execution log (`agent_scientist_log.md`)](../../../runs/TASK-014/run_002_igdesign_legacy_530e055d9c2d/logs/agent_scientist_log.md)
- [Execution log (`execution_summary.md`)](../../../runs/TASK-014/run_002_igdesign_legacy_530e055d9c2d/logs/execution_summary.md)
- [Run code (`compute_scrmsd.py`)](../../../runs/TASK-014/run_002_igdesign_legacy_530e055d9c2d/code/compute_scrmsd.py)
- [Run code (`evaluate_aar.py`)](../../../runs/TASK-014/run_002_igdesign_legacy_530e055d9c2d/code/evaluate_aar.py)
- [Run code (`make_configs.py`)](../../../runs/TASK-014/run_002_igdesign_legacy_530e055d9c2d/code/make_configs.py)
- [Run code (`make_figures.py`)](../../../runs/TASK-014/run_002_igdesign_legacy_530e055d9c2d/code/make_figures.py)
- [Run code (`run_igdesign_mmap.py`)](../../../runs/TASK-014/run_002_igdesign_legacy_530e055d9c2d/code/run_igdesign_mmap.py)
- [Run code (`select_candidates.py`)](../../../runs/TASK-014/run_002_igdesign_legacy_530e055d9c2d/code/select_candidates.py)
- [Result package report](REPORT.md)
- [Scientific report](scientific_report.md)
- [Provenance record](provenance.json)
- [Shortlist](shortlist.csv)
- [Candidates table](candidates.csv)
- [Metrics table](metrics.csv)
- [Benchmark comparison](benchmark_comparison.csv)
- [Archived run metadata](run.json)
- [Task benchmark comparison (`agent_scientist_vs_reference.md`)](../../../benchmark/evaluation/TASK-014/comparisons/agent_scientist_vs_reference.md)
- [Task benchmark comparison (`agent_scientist_vs_specialist.md`)](../../../benchmark/evaluation/TASK-014/comparisons/agent_scientist_vs_specialist.md)
- [Task benchmark comparison (`specialist_vs_reference.md`)](../../../benchmark/evaluation/TASK-014/comparisons/specialist_vs_reference.md)
