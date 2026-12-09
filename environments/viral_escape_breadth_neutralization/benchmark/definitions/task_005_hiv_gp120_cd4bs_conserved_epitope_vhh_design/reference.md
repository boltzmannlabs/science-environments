# Benchmark: HIV-1 gp120 CD4-Binding-Site Conserved Epitope VHH Design

**Task ID:** `task_005_hiv_gp120_cd4bs_conserved_epitope_vhh_design`

**Task:** [HIV-1 gp120 CD4-Binding-Site Conserved Epitope VHH Design](../../../tasks/task_005_hiv_gp120_cd4bs_conserved_epitope_vhh_design/task.md)

## Target and Published Comparison Scope

**Domain context:** Recessed, heavily glycosylated viral canyon epitope (HIV-1 gp120). **Endpoint:** CD4bs pocket burial, glycan-shield clearance and multi-clade breadth (Clades A, B, C).

**Published dataset / anchor scope:** CATNAP HIV bnAb database + J3 VHH / VRC01-class crystal structures.

## Paper-Reported Computational Results and Reference Anchors

**Primary Sources:** McCoy et al. (*J Exp Med* 2012) J3 VHH; Yoon et al. (*NAR* 2015) CATNAP database.

| Reference / Baseline | Metric / Anchor | Reported Scope / Value |
| --- | --- | --- |
| J3 VHH | Nanobody HIV bnAb benchmark | Neutralizes >95% of tested HIV-1 strains via CD4bs mimicry |
| CATNAP database | Neutralization breadth archive | Standard multi-clade HIV-1 bnAb IC50 reference |

Paper-reported values remain strictly separate from newly computed run outputs. Populate `benchmark/evaluation/task_005_hiv_gp120_cd4bs_conserved_epitope_vhh_design/cross_run/` only after completed calculations produce comparable records.

## Metric Definitions and Comparison Rules

- State clearly whether evaluation used monomeric gp120 or native-like SOSIP trimer.
