# Benchmark: HER2 Biparatopic Bispecific (Zanidatamab) Trans-Binding and Receptor Clustering Geometry

**Task ID:** `task_012_her2_biparatopic_zanidatamab_trans_clustering`

**Task:** [HER2 Biparatopic Bispecific (Zanidatamab) Trans-Binding and Receptor Clustering Geometry](../../../tasks/task_012_her2_biparatopic_zanidatamab_trans_clustering/task.md)

## Target and Published Comparison Scope

**Targets:** Human HER2 ectodomain (Domain II + Domain IV). **Format:** Asymmetric biparatopic Fab–scFv–Fc (Zanidatamab / Azymetric format).

**Published dataset / anchor scope:** Weisser, Sanches, Escobar-Cabrera et al., *Nature Communications* 14:1394 (2023); Cryo-EM **EMD-29044**.

## Paper-Reported Computational Results and Reference Anchors

**Primary Sources:** Weisser, Sanches, Escobar-Cabrera et al., *Nature Communications* 14:1394 (2023); Cryo-EM EMD-29044.

| Reference / Baseline | Metric / Anchor | Reported Scope / Value |
| --- | --- | --- |
| Zanidatamab (Weisser et al. 2023) | Mechanism anchor | Strictly binds HER2 in *trans* across Domain IV & II, forming polarized clusters that trigger potent CDC and internalization |
| Trastuzumab + Pertuzumab mix | Monospecific control | Does not enforce obligate trans-chain lattice crosslinking |

Published reference values remain strictly separate from newly computed measurements. Populate `benchmark/evaluation/task_012_her2_biparatopic_zanidatamab_trans_clustering/cross_run/` only after completed calculations produce comparable run results.

## Metric Definitions and Comparison Rules

- Report cis strain energy/distance and trans complex geometry side-by-side.
