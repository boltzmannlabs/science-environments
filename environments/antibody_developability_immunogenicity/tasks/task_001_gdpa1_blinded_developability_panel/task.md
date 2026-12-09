# Task: task_001_gdpa1_blinded_developability_panel

**Ginkgo GDPa1 / AbDev Blinded Multi-Endpoint Developability Benchmark**

## Description

Predict five standardized experimental developability endpoints (HIC hydrophobicity, thermostability Tm, AC-SINS self-association, expression titer, and polyreactivity) on the Ginkgo Datapoints GDPa1 clinical antibody dataset (246 clinical antibodies + 80 held-out test antibodies).

## Target

**Target:** Clinical-Stage Therapeutic IgG1 mAb Panel (246 train/CV + 80 held-out mAbs, incl. adalimumab, trastuzumab, bevacizumab, nivolumab, pembrolizumab)\
**Evaluated Property / Endpoint:** HIC hydrophobicity, Tm, AC-SINS self-association, HEK expression titer, PSR polyreactivity\
**Reference Dataset:** Ginkgo Datapoints GDPa1 / AbDev Competition (PROPHET-Ab)\
**Antibody Format:** Paired VH/VL clinical IgG1\
**Objective:** Multi-endpoint blinded developability ranking and regression without sequence-cluster leakage

## Starting Inputs

- Load pinned GDPa1 paired VH/VL sequences and declared cross-validation / held-out splits.
- Record exact dataset commit/version hash and preserve held-out test labels hidden until predictions are frozen.

## Design Constraints

- Score all 5 endpoints separately; do not collapse into a single undocumented composite score.
- Enforce cluster-based (sequence-identity) splits to prevent antibody-lineage leakage.
- Preserve signed Spearman rho and Pearson r for every endpoint.

## Evaluation Metrics

| Criterion | Measurements and Evidence | Evaluation Rule |
| --- | --- | --- |
| Rank agreement per endpoint | Signed Spearman rho (HIC, Tm, AC-SINS, Titer, PSR) | Computed separately on the 80-antibody held-out set. |
| Calibration & error | RMSE, MAE, top-20% liability recall | Reported per endpoint with 95% bootstrap CI. |
| Coverage | Evaluated count and failure accounting | 100% of test sequences scored or explicitly flagged. |

Source references: Ginkgo Datapoints AbDev Competition (2025; *mAbs*, Feb 2026); GDPa1 dataset (HuggingFace).

Computational reference: [task-specific benchmark](../../benchmark/definitions/task_001_gdpa1_blinded_developability_panel/reference.md).

## Expected Output

**Format:** `antibody_developability_bundle`\
**Directory after execution:** `results/task_001_gdpa1_blinded_developability_panel/<run_id>/`

- `run.json`: scientific configuration, input identities, tools, parameters and artifact paths.
- `report.md`: performed methods, calculated findings, comparison scope, limitations and artifact links.
- `candidates.csv`: complete candidate or record inventory with stable IDs and evaluation status.
- `shortlist.csv`: selected candidates or decisions with ranks and declared selection rule.
- `metrics.csv`: calculated measurements with metric definitions, units and evaluated population.
- `benchmark_comparison.csv`: paper-reported reference values and newly calculated values in separately scoped records.
- `provenance.json`: SHA-256 checksums for all produced artifacts linked to `task_id` and `run_id`.
- `raw/` and `structures/`: native tool outputs and predicted structures when structural methods are used.

For a completed run, retain methods and prepared inputs under `runs/task_001_gdpa1_blinded_developability_panel/<run_id>/` and configuration under `config/tasks/task_001_gdpa1_blinded_developability_panel/<run_id>.json`, following the [environment specification](../../ENVIRONMENT_SPEC.md).

## Important Instructions

- Report intrinsic (HIC, Tm) and extrinsic/interaction (AC-SINS, PSR, titer) performance separately.
- Compare zero-shot PLM baselines against structure-aware and fine-tuned models under identical splits.

## Repository traceability

- task_id: `task_001_gdpa1_blinded_developability_panel`
- Environment: `antibody_developability_immunogenicity`
- [Benchmark reference](../../benchmark/definitions/task_001_gdpa1_blinded_developability_panel/reference.md)
- [Execution records](../../runs/task_001_gdpa1_blinded_developability_panel/)
