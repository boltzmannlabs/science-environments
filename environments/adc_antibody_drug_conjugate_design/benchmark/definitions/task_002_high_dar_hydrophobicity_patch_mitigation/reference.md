# Benchmark: High-DAR (DAR 4 vs. DAR 8) Hydrophobicity and Aggregation Mitigation

**Task ID:** `task_002_high_dar_hydrophobicity_patch_mitigation`

**Task:** [High-DAR (DAR 4 vs. DAR 8) Hydrophobicity and Aggregation Mitigation](../../../tasks/task_002_high_dar_hydrophobicity_patch_mitigation/task.md)

## Target and Published Comparison Scope

**Domain context:** Hydrophobic-payload ADC solubility and PK optimization. **Endpoint:** Delta hydrophobic SASA / HIC-retention shift across DAR 2/4/8 and linker polarity variants.

**Published dataset / anchor scope:** Published DAR-series HIC/aggregation benchmarks (e.g., Lyon et al. *Nat Biotechnol* 2015 PEGylated/hydrophilic linkers; ADCdb DAR records).

## Paper-Reported Computational Results and Reference Anchors

**Primary Sources:** Lyon et al., *Nat Biotechnol* 33:733 (2015); *ADCdb* (*NAR* 2024).

| Reference / Baseline | Metric / Anchor | Reported Scope / Value |
| --- | --- | --- |
| Lyon et al. (2015) | DAR=8 masking rule | Hydrophilic PEG/glucuronide linkers rescue plasma clearance of high-DAR auristatin ADCs |

Paper-reported values remain strictly separate from newly computed run outputs. Populate `benchmark/evaluation/task_002_high_dar_hydrophobicity_patch_mitigation/cross_run/` only after completed calculations produce comparable records.

## Metric Definitions and Comparison Rules

- Report unconjugated mAb, standard-linker ADC, and hydrophilic-linker ADC side-by-side.
