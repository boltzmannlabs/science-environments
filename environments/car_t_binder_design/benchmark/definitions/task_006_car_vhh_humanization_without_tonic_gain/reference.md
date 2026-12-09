# Benchmark: Camelid VHH-CAR Humanization Without Inducing Surface Aggregation or Tonic Signaling

**Task ID:** `task_006_car_vhh_humanization_without_tonic_gain`

**Task:** [Camelid VHH-CAR Humanization Without Inducing Surface Aggregation or Tonic Signaling](../../../tasks/task_006_car_vhh_humanization_without_tonic_gain/task.md)

## Target and Published Comparison Scope

**Domain context:** Immunogenicity mitigation for camelid VHH-CAR therapies. **Endpoint:** Humanness gain (OASis / germline %) + preserved FR2 solubility & zero tonic-patch regression.

**Published dataset / anchor scope:** NbBench / AbNatiV VHH humanness benchmarks + clinical VHH-CAR humanization cases.

## Paper-Reported Computational Results and Reference Anchors

**Primary Sources:** NbBench (arXiv 2024–2025); Ramon et al., *AbNatiV* (*Nat Mach Intell* 2024).

| Reference / Baseline | Metric / Anchor | Reported Scope / Value |
| --- | --- | --- |
| FR2 hallmark preservation rule | VHH solubility anchor | Maintaining hydrophilic FR2 residues prevents VHH-CAR aggregation during humanization |

Paper-reported values remain strictly separate from newly computed run outputs. Populate `benchmark/evaluation/task_006_car_vhh_humanization_without_tonic_gain/cross_run/` only after completed calculations produce comparable records.

## Metric Definitions and Comparison Rules

- Report humanness gain and FR2 hydrophobic patch change side-by-side.
