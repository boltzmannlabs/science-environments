# Benchmark: Surrogate Cytokine Agonist Bispecific / Trispecific Receptor-Dimerization Geometry (IL-2Rβ/γc/CD25)

**Task ID:** `task_019_surrogate_cytokine_agonist_receptor_dimerization_geometry`

**Task:** [Surrogate Cytokine Agonist Bispecific / Trispecific Receptor-Dimerization Geometry (IL-2Rβ/γc/CD25)](../../../tasks/task_019_surrogate_cytokine_agonist_receptor_dimerization_geometry/task.md)

## Target and Published Comparison Scope

**Targets:** Human IL-2R trimeric complex (CD25 / CD122 / CD132). **Format:** Geometry-optimized bispecific/trispecific IgG-VHH or Fab-VHH receptor agonist.

**Published dataset / anchor scope:** Vlykhopiy et al. (*Nature Communications* 2026, Treg-selective IL-2R trispecific agonist) + native IL-2–IL-2R crystal complex (PDB 2B5I).

## Paper-Reported Computational Results and Reference Anchors

**Primary Sources:** Vlykhopiy et al., *Nature Communications* (2026); Wang et al., *Science* 310:1159 (2005, PDB 2B5I).

| Reference / Baseline | Metric / Anchor | Reported Scope / Value |
| --- | --- | --- |
| Vlykhopiy et al. (Nat Commun 2026) | Geometry-driven agonism | Demonstrates that antibody spatial configuration strictly dictates IL-2R trimerization and Treg selectivity |
| Native IL-2–IL-2R (PDB 2B5I) | Structural geometry anchor | Reference inter-receptor membrane-anchor spacing and orientation for productive STAT5 signaling |

Published reference values remain strictly separate from newly computed measurements. Populate `benchmark/evaluation/task_019_surrogate_cytokine_agonist_receptor_dimerization_geometry/cross_run/` only after completed calculations produce comparable run results.

## Metric Definitions and Comparison Rules

- Geometry match is a necessary computational proxy, not proof of cellular STAT5 phosphorylation; state this limitation explicitly.
