# Task: task_010_mhc2_tcell_epitope_deimmunization

**MHC-II T-Cell Epitope Prediction and De-Immunization Screening**

## Description

Scan therapeutic antibody sequences for promiscuous HLA-II (DR/DP/DQ) T-cell epitopes excluding human germline-tolerized peptides, and evaluate agreement with clinical anti-drug antibody (ADA) incidence.

## Target

**Target:** Clinical Therapeutic mAb ADA Cohort (chimeric: infliximab, rituximab; humanized: trastuzumab, bococizumab; human: adalimumab, ustekinumab)\
**Evaluated Property / Endpoint:** Non-germline HLA-II (27-allele IEDB supertype) T-cell epitope burden vs. clinical ADA (%)\
**Reference Dataset:** Thera-SAbDab / FLAb2 clinical ADA incidence dataset\
**Antibody Format:** Paired VH/VL therapeutic mAbs\
**Objective:** Predict clinical ADA risk and propose MHC-II epitope-disrupting edits without breaking paratope/fold

## Starting Inputs

- Load clinical mAb paired sequences with documented clinical ADA percentages and FDA/EMA label provenance.

## Design Constraints

- Subtract human germline-matched 9-mer cores (central tolerance filter) before scoring epitope load.
- Follow FDA risk-based immunogenicity framing: never equate sequence-only MHC-II scores with clinical ADA certainty.

## Evaluation Metrics

| Criterion | Measurements and Evidence | Evaluation Rule |
| --- | --- | --- |
| Clinical ADA correlation | Spearman rho and AUROC for high-ADA (>15%) mAbs | Evaluated across HLA supertype panel. |
| De-immunization edits | Reduction in promiscuous strong-binder 9-mers + stability preservation | For editable candidate subset. |

Source references: FDA Immunogenicity Guidance (2014); Prihoda et al. (*mAbs* 2022); FLAb2 immunogenicity subset (2025).

Computational reference: [task-specific benchmark](../../benchmark/definitions/task_010_mhc2_tcell_epitope_deimmunization/reference.md).

## Expected Output

**Format:** `antibody_developability_bundle`\
**Directory after execution:** `results/task_010_mhc2_tcell_epitope_deimmunization/<run_id>/`

- `run.json`: scientific configuration, input identities, tools, parameters and artifact paths.
- `report.md`: performed methods, calculated findings, comparison scope, limitations and artifact links.
- `candidates.csv`: complete candidate or record inventory with stable IDs and evaluation status.
- `shortlist.csv`: selected candidates or decisions with ranks and declared selection rule.
- `metrics.csv`: calculated measurements with metric definitions, units and evaluated population.
- `benchmark_comparison.csv`: paper-reported reference values and newly calculated values in separately scoped records.
- `provenance.json`: SHA-256 checksums for all produced artifacts linked to `task_id` and `run_id`.
- `raw/` and `structures/`: native tool outputs and predicted structures when structural methods are used.

For a completed run, retain methods and prepared inputs under `runs/task_010_mhc2_tcell_epitope_deimmunization/<run_id>/` and configuration under `config/tasks/task_010_mhc2_tcell_epitope_deimmunization/<run_id>.json`, following the [environment specification](../../ENVIRONMENT_SPEC.md).

## Important Instructions

- Document the exact HLA allele panel and peptide-binding rank threshold (e.g., %Rank <= 2% or 10%).

## Repository traceability

- task_id: `task_010_mhc2_tcell_epitope_deimmunization`
- Environment: `antibody_developability_immunogenicity`
- [Benchmark reference](../../benchmark/definitions/task_010_mhc2_tcell_epitope_deimmunization/reference.md)
- [Execution records](../../runs/task_010_mhc2_tcell_epitope_deimmunization/)
