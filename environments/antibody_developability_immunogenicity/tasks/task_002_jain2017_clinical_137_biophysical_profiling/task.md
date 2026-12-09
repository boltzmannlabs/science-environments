# Task: task_002_jain2017_clinical_137_biophysical_profiling

**Jain et al. (2017) 137 Clinical-Stage mAb Biophysical Risk Profiling**

## Description

Compute 3D structural and sequence developability descriptors across the 137 clinical-stage monoclonal antibodies from Jain et al. (2017) and evaluate agreement with the 12 experimental biophysical assays and clinical-flag thresholds.

## Target

**Target:** 137 Clinical-Stage Therapeutic mAbs (Phase II/III & FDA/EMA-approved, e.g., trastuzumab, adalimumab, bococizumab, briakinumab)\
**Evaluated Property / Endpoint:** 12 biophysical assays (HEK titer, Tm, SEC, CSI-BLI, SMAC, AC-SINS, HIC, CIC, ELISA, PSR, BVP, SGAC-SINS)\
**Reference Dataset:** Jain et al., *PNAS* 2017 (137 clinical mAbs) + OPIG TAP guidelines\
**Antibody Format:** Paired VH/VL variable domains in IgG1 backbone\
**Objective:** Clinical biophysical risk-flag prediction and 3D structural descriptor benchmarking

## Starting Inputs

- Load verified 137 VH/VL sequences and Jain et al. (2017) assay table with clinical-stage status.
- Generate or load 3D Fv models (e.g., ABodyBuilder2/IgFold) and record structure hashes.

## Design Constraints

- Keep the 4 assay clusters (self-interaction, hydrophobicity, polyreactivity, stability/expression) distinct.
- Report both continuous rank correlation and binary red-flag AUROC using Jain 10% clinical cutoff.

## Evaluation Metrics

| Criterion | Measurements and Evidence | Evaluation Rule |
| --- | --- | --- |
| Assay rank correlation | Signed Spearman rho across each of 12 assays | Matched row population with missing-assay accounting. |
| Clinical red-flag detection | AUROC and AUPRC for >=2 assay flags | Evaluated under leave-one-cluster-out CV. |

Source references: Jain et al., *PNAS* 114(5):944–949 (2017); Raybould et al. TAP (*PNAS* 2019).

Computational reference: [task-specific benchmark](../../benchmark/definitions/task_002_jain2017_clinical_137_biophysical_profiling/reference.md).

## Expected Output

**Format:** `antibody_developability_bundle`\
**Directory after execution:** `results/task_002_jain2017_clinical_137_biophysical_profiling/<run_id>/`

- `run.json`: scientific configuration, input identities, tools, parameters and artifact paths.
- `report.md`: performed methods, calculated findings, comparison scope, limitations and artifact links.
- `candidates.csv`: complete candidate or record inventory with stable IDs and evaluation status.
- `shortlist.csv`: selected candidates or decisions with ranks and declared selection rule.
- `metrics.csv`: calculated measurements with metric definitions, units and evaluated population.
- `benchmark_comparison.csv`: paper-reported reference values and newly calculated values in separately scoped records.
- `provenance.json`: SHA-256 checksums for all produced artifacts linked to `task_id` and `run_id`.
- `raw/` and `structures/`: native tool outputs and predicted structures when structural methods are used.

For a completed run, retain methods and prepared inputs under `runs/task_002_jain2017_clinical_137_biophysical_profiling/<run_id>/` and configuration under `config/tasks/task_002_jain2017_clinical_137_biophysical_profiling/<run_id>.json`, following the [environment specification](../../ENVIRONMENT_SPEC.md).

## Important Instructions

- Compare TAP 5-metric structural guidelines against PLM and ML predictors.
- Do not treat clinical approval alone as proof of absence of biophysical liabilities.

## Repository traceability

- task_id: `task_002_jain2017_clinical_137_biophysical_profiling`
- Environment: `antibody_developability_immunogenicity`
- [Benchmark reference](../../benchmark/definitions/task_002_jain2017_clinical_137_biophysical_profiling/reference.md)
- [Execution records](../../runs/task_002_jain2017_clinical_137_biophysical_profiling/)
