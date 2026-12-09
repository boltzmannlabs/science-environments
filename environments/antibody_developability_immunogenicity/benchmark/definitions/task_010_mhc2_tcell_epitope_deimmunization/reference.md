# Benchmark: MHC-II T-Cell Epitope Prediction and De-Immunization Screening

**Task ID:** `task_010_mhc2_tcell_epitope_deimmunization`

**Task:** [MHC-II T-Cell Epitope Prediction and De-Immunization Screening](../../../tasks/task_010_mhc2_tcell_epitope_deimmunization/task.md)

## Target and Published Comparison Scope

**Domain context:** Clinical immunogenicity (ADA) risk assessment for therapeutic mAbs. **Endpoint:** Non-germline MHC-II epitope burden vs. clinical ADA rate (%).

**Published dataset / anchor scope:** Thera-SAbDab / clinical ADA incidence datasets + BioPhi / NetMHCIIpan reference alleles.

## Paper-Reported Computational Results and Reference Anchors

**Primary Sources:** FDA Immunogenicity Guidance (2014); Prihoda et al. (*mAbs* 2022); FLAb2 immunogenicity subset (2025).

| Reference / Baseline | Metric / Anchor | Reported Scope / Value |
| --- | --- | --- |
| FLAb2 immunogenicity (2025) | ADA benchmark | Clinical ADA incidence across therapeutic mAbs with chimeric/humanized/human stratification |
| NetMHCIIpan / MixMHC2pred | Standard allele set | Greenbaum / IEDB 27-allele HLA-II reference panel |

Paper-reported values remain strictly separate from newly computed run outputs. Populate `benchmark/evaluation/task_010_mhc2_tcell_epitope_deimmunization/cross_run/` only after completed calculations produce comparable records.

## Metric Definitions and Comparison Rules

- Always report chimeric/humanized/fully-human origin stratification to avoid confounding ADA correlations.
