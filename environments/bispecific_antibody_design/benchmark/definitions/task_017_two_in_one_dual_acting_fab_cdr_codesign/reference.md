# Benchmark: Two-in-One / Dual-Acting Fab (DAF) Multi-Objective CDR Co-Design (HER2 + VEGF bH1 Series)

**Task ID:** `task_017_two_in_one_dual_acting_fab_cdr_codesign`

**Task:** [Two-in-One / Dual-Acting Fab (DAF) Multi-Objective CDR Co-Design (HER2 + VEGF bH1 Series)](../../../tasks/task_017_two_in_one_dual_acting_fab_cdr_codesign/task.md)

## Target and Published Comparison Scope

**Targets:** Human HER2 and Human VEGF recognized by a single Fv binding site. **Format:** Conventional IgG / Fab with dual-specific variable domain (bH1 / bH1-44 lineage).

**Published dataset / anchor scope:** Bostrom et al. (*Science* 2009; *PLOS ONE* 2011, bH1 / bH1-44 HER2+VEGF crystal structures 3BE1 & 3BDY) + Genentech dual-DMS panels.

## Paper-Reported Computational Results and Reference Anchors

**Primary Sources:** Bostrom et al., *Science* 323:1610 (2009); Bostrom et al., *PLOS ONE* 6:e17887 (2011); Genentech dual-specificity DMS studies.

| Reference / Baseline | Metric / Anchor | Reported Scope / Value |
| --- | --- | --- |
| bH1 -> bH1-44 (Bostrom 2009/2011) | Two-in-One benchmark | Affinity-matured Herceptin variant binding both HER2 (~0.2 nM) and VEGF (~3 nM) via plastic CDRs |

Published reference values remain strictly separate from newly computed measurements. Populate `benchmark/evaluation/task_017_two_in_one_dual_acting_fab_cdr_codesign/cross_run/` only after completed calculations produce comparable run results.

## Metric Definitions and Comparison Rules

- Report HER2 and VEGF metrics in separate columns; single-target gains with >2 kcal/mol loss on the second target are failures.
