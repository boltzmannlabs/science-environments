# Benchmark: Enzymatic Conjugation Tag and Site Placement (Sortase A / mTGase / AJICAP)

**Task ID:** `task_004_enzymatic_conjugation_tag_placement`

**Task:** [Enzymatic Conjugation Tag and Site Placement (Sortase A / mTGase / AJICAP)](../../../tasks/task_004_enzymatic_conjugation_tag_placement/task.md)

## Target and Published Comparison Scope

**Domain context:** Chemoenzymatic site-specific ADC conjugation. **Endpoint:** Motif solvent accessibility, conformational flexibility, FcRn/FcγR non-interference and immunogenicity risk.

**Published dataset / anchor scope:** Published mTGase (Q295 / aglycosylated N297Q) and Sortase A / AJICAP conjugation site panels.

## Paper-Reported Computational Results and Reference Anchors

**Primary Sources:** Dennler et al. (*Bioconjug Chem* 2014) mTGase Q295; Yamada et al. (*Angew Chem* 2019) AJICAP.

| Reference / Baseline | Metric / Anchor | Reported Scope / Value |
| --- | --- | --- |
| Q295 (mTGase, N297Q/deglycosylated) | Homogeneous DAR=2/4 | Native Fc glutamine site requiring N297 glycan removal for mTGase access |
| AJICAP (K248 / K288) | Native IgG conjugation | Affinity-peptide directed site-specific lysine conjugation without antibody mutagenesis |

Paper-reported values remain strictly separate from newly computed run outputs. Populate `benchmark/evaluation/task_004_enzymatic_conjugation_tag_placement/cross_run/` only after completed calculations produce comparable records.

## Metric Definitions and Comparison Rules

- Compare engineered-tag vs. native-site (AJICAP/Q295) trade-offs explicitly.
