# Benchmark: Orthogonal Fab VH–VL (+ CH1–CL) Interface Design (Lewis 2014 / Froning 2017 / Dillon 2017)

**Task ID:** `task_016_orthogonal_fab_vh_vl_interface_design`

**Task:** [Orthogonal Fab VH–VL (+ CH1–CL) Interface Design (Lewis 2014 / Froning 2017 / Dillon 2017)](../../../tasks/task_016_orthogonal_fab_vh_vl_interface_design/task.md)

## Target and Published Comparison Scope

**Targets:** Dual-Fab IgG-like bispecific VH–VL (and paired CH1–CL) interfaces. **Format:** Four-chain IgG1 bispecific (two orthogonal Fab arms).

**Published dataset / anchor scope:** Lewis et al. (*Nat Biotechnol* 32:191, 2014), Froning et al. (*Protein Sci* 2017), Dillon et al. (*mAbs* 2017).

## Paper-Reported Computational Results and Reference Anchors

**Primary Sources:** Lewis et al., *Nat Biotechnol* 32:191–198 (2014); Froning et al., *Protein Sci* 26:2021 (2017); Dillon et al., *mAbs* 9:213 (2017).

| Reference / Baseline | Metric / Anchor | Reported Scope / Value |
| --- | --- | --- |
| Lewis et al. (Nat Biotechnol 2014) | Foundational orthogonal Fab | Rosetta multistate VH–VL + CH1–CL design achieving >90% cognate pairing in single-cell co-expression |
| Froning (2017) & Dillon (2017) | Germline transferability | Extended orthogonal interface rules across diverse kappa/lambda germlines and IgG formats |

Published reference values remain strictly separate from newly computed measurements. Populate `benchmark/evaluation/task_016_orthogonal_fab_vh_vl_interface_design/cross_run/` only after completed calculations produce comparable run results.

## Metric Definitions and Comparison Rules

- Distinct from CH1–Cκ-only `task_004`: explicitly score VH–VL contributions separately from constant-domain contributions.
