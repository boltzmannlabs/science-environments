# Benchmark: Complete Fc Effector Silencing Benchmark (LALA, LALA-PG, STR)

**Task ID:** `task_003_complete_fc_effector_silencing_panel`

**Task:** [Complete Fc Effector Silencing Benchmark (LALA, LALA-PG, STR)](../../../tasks/task_003_complete_fc_effector_silencing_panel/task.md)

## Target and Published Comparison Scope

**Domain context:** Safety-critical Fc silencing for checkpoint blockers, TCEs and ADCs. **Endpoint:** Abolition of FcγRI/IIA/IIIA/C1q binding + retention of FcRn & Tm.

**Published dataset / anchor scope:** Classical silencing panels (LALA, LALA-PG, STR: L234S/L235T/G236R, N297A/G) + FcGPT silent cluster.

## Paper-Reported Computational Results and Reference Anchors

**Primary Sources:** Schlothauer et al. (*PEDS* 2016) LALA-PG; Wilkinson et al. (*PLOS ONE* 2021) STR; Irvine et al. *FcGPT* (bioRxiv 2025/2026).

| Reference / Baseline | Metric / Anchor | Reported Scope / Value |
| --- | --- | --- |
| LALA (L234A/L235A) | Baseline silencing | Reduces FcγR binding; residual FcγRI/C1q in sensitive assays |
| LALA-PG (L234A/L235A/P329G) | Gold-standard silencing | Abolishes FcγR and C1q binding while retaining FcRn |
| STR (L234S/L235T/G236R) | Aglycosylation-free silencing | Complete FcγR/C1q silencing with high CH2 stability |

Paper-reported values remain strictly separate from newly computed run outputs. Populate `benchmark/evaluation/task_003_complete_fc_effector_silencing_panel/cross_run/` only after completed calculations produce comparable records.

## Metric Definitions and Comparison Rules

- Score every receptor in the safety panel independently; do not report a single averaged silencing score.
