# Task: task_007_psr_polyreactivity_and_offtarget_risk_prediction

**Polyreactivity (PSR / BVP / ELISA) Non-Specificity Prediction**

## Description

Predict polyspecificity reagent (PSR) and non-specific binding liabilities across clinical and discovery antibody panels, evaluating electrostatic positive patches and CDR composition.

## Target

**Target:** Clinical & Discovery Polyreactive mAb Cohort (high-PSR controls: bococizumab, briakinumab; low-PSR control: trastuzumab)\
**Evaluated Property / Endpoint:** Polyspecificity reagent (PSR), BVP ELISA, and DNA/insulin polyreactivity\
**Reference Dataset:** Jain 2017 PSR/BVP + GDPa1 PSR + FLAb2 polyreactivity studies\
**Antibody Format:** Paired VH/VL IgG\
**Objective:** Detect polyreactive antibodies under cluster-grouped (<=80% CDRH3 identity) splits

## Starting Inputs

- Load paired VH/VL sequences and binary/continuous polyreactivity assay labels with study IDs.

## Design Constraints

- Use cluster-grouped cross-validation (<=80% CDRH3 identity) to prevent data leakage.
- Report both AUROC/AUPRC and Spearman rho.

## Evaluation Metrics

| Criterion | Measurements and Evidence | Evaluation Rule |
| --- | --- | --- |
| Ranking | Signed Spearman rho | Per study and held-out clinical panel. |
| Classification | AUROC and precision@top-20% flagged | Evaluated at declared polyreactivity cutoff. |

Source references: FLAb2 (bioRxiv, Dec 2025); GDPa1/AbDev (*mAbs* 2026); Jain et al. (*PNAS* 2017).

Computational reference: [task-specific benchmark](../../benchmark/definitions/task_007_psr_polyreactivity_and_offtarget_risk_prediction/reference.md).

## Expected Output

**Format:** `antibody_developability_bundle`\
**Directory after execution:** `results/task_007_psr_polyreactivity_and_offtarget_risk_prediction/<run_id>/`

- `run.json`: scientific configuration, input identities, tools, parameters and artifact paths.
- `report.md`: performed methods, calculated findings, comparison scope, limitations and artifact links.
- `candidates.csv`: complete candidate or record inventory with stable IDs and evaluation status.
- `shortlist.csv`: selected candidates or decisions with ranks and declared selection rule.
- `metrics.csv`: calculated measurements with metric definitions, units and evaluated population.
- `benchmark_comparison.csv`: paper-reported reference values and newly calculated values in separately scoped records.
- `provenance.json`: SHA-256 checksums for all produced artifacts linked to `task_id` and `run_id`.
- `raw/` and `structures/`: native tool outputs and predicted structures when structural methods are used.

For a completed run, retain methods and prepared inputs under `runs/task_007_psr_polyreactivity_and_offtarget_risk_prediction/<run_id>/` and configuration under `config/tasks/task_007_psr_polyreactivity_and_offtarget_risk_prediction/<run_id>.json`, following the [environment specification](../../ENVIRONMENT_SPEC.md).

## Important Instructions

- Highlight the known generalization gap for extrinsic polyreactivity assays in current PLMs.

## Repository traceability

- task_id: `task_007_psr_polyreactivity_and_offtarget_risk_prediction`
- Environment: `antibody_developability_immunogenicity`
- [Benchmark reference](../../benchmark/definitions/task_007_psr_polyreactivity_and_offtarget_risk_prediction/reference.md)
- [Execution records](../../runs/task_007_psr_polyreactivity_and_offtarget_risk_prediction/)
