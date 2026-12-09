# Benchmark: scFv vs. VHH CAR-T Surface Aggregation and Tonic-Signaling Risk Screening

**Task ID:** `task_001_scfv_vs_vhh_car_aggregation_and_tonic_risk`

**Task:** [scFv vs. VHH CAR-T Surface Aggregation and Tonic-Signaling Risk Screening](../../../tasks/task_001_scfv_vs_vhh_car_aggregation_and_tonic_risk/task.md)

## Target and Published Comparison Scope

**Domain context:** Antigen-independent CAR tonic signaling & T-cell exhaustion prevention. **Endpoint:** Surface aggregation/patch risk score and tonic-signaling classification (high vs. low tonic).

**Published dataset / anchor scope:** Matched scFv vs. VHH CAR panels (e.g., CD123, BCMA, GD2 14g2a high-tonic vs. CD19 FMC63 low-tonic benchmarks).

## Paper-Reported Computational Results and Reference Anchors

**Primary Sources:** Long et al. (*Nat Med* 2015) GD2 14g2a tonic signaling; Barden et al. (*JITC* 2024, doi:10.1136/jitc-2024-010208); matched CD123 VHH vs. scFv CAR benchmarks (2024–2025).

| Reference / Baseline | Metric / Anchor | Reported Scope / Value |
| --- | --- | --- |
| GD2 14g2a scFv vs. CD19 FMC63 scFv | Canonical tonic benchmark | 14g2a exhibits strong positive-patch-driven clustering and exhaustion; FMC63 is low-tonic |
| VHH vs. scFv (matched CD123 K_D) | Format comparison | VHH eliminates VH–VL interface aggregation, improving surface expression and persistence |

Paper-reported values remain strictly separate from newly computed run outputs. Populate `benchmark/evaluation/task_001_scfv_vs_vhh_car_aggregation_and_tonic_risk/cross_run/` only after completed calculations produce comparable records.

## Metric Definitions and Comparison Rules

- Keep scFv and VHH format comparisons matched on target affinity where available.
