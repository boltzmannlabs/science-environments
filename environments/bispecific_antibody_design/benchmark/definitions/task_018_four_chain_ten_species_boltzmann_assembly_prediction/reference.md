# Benchmark: Four-Chain IgG (10-Species) Boltzmann Thermodynamic Assembly Prediction vs. LC-MS

**Task ID:** `task_018_four_chain_ten_species_boltzmann_assembly_prediction`

**Task:** [Four-Chain IgG (10-Species) Boltzmann Thermodynamic Assembly Prediction vs. LC-MS](../../../tasks/task_018_four_chain_ten_species_boltzmann_assembly_prediction/task.md)

## Target and Published Comparison Scope

**Targets:** Complete 4-chain IgG combinatorial assembly space (H1H2L1L2 + 9 homodimer/mispaired species). **Format:** 10-species thermodynamic ensemble of 4-chain IgG1 bispecifics.

**Published dataset / anchor scope:** Published 4-chain bispecific LC-MS assembly datasets (e.g., orthogonal Fab + KiH/electrostatic steering co-expression panels).

## Paper-Reported Computational Results and Reference Anchors

**Primary Sources:** Lewis et al. (*Nat Biotechnol* 2014); Adimab (*mAbs* 2025); 4-chain intact/IdeS LC-MS thermodynamic assembly benchmarks.

| Reference / Baseline | Metric / Anchor | Reported Scope / Value |
| --- | --- | --- |
| Random 4-chain assembly | Theoretical baseline | Only 12.5% target H1H2L1L2 among 10 possible species without interface engineering |
| Engineered CH3 + Fab | High-purity target | >90–95% H1H2L1L2 validated by intact & IdeS-subunit LC-MS |

Published reference values remain strictly separate from newly computed measurements. Populate `benchmark/evaluation/task_018_four_chain_ten_species_boltzmann_assembly_prediction/cross_run/` only after completed calculations produce comparable run results.

## Metric Definitions and Comparison Rules

- Explicitly flag mass-isobaric species (H1H2L1L2 vs. H1H2L2L1) that require Fab-level / IdeS LC-MS resolution.
