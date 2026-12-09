# Benchmark: Tandem Dual-Targeting VHH-CAR Domain Order and Linker Engineering

**Task ID:** `task_005_tandem_vhh_car_orientation_and_linker_design`

**Task:** [Tandem Dual-Targeting VHH-CAR Domain Order and Linker Engineering](../../../tasks/task_005_tandem_vhh_car_orientation_and_linker_design/task.md)

## Target and Published Comparison Scope

**Domain context:** Antigen-escape-resistant dual-targeting VHH-CAR (OR-gate). **Endpoint:** Simultaneous/independent target accessibility, zero inter-domain clash, and tandem folding/aggregation score.

**Published dataset / anchor scope:** Published tandem VHH-CAR constructs (e.g., cilta-cel biparatopic anti-BCMA VHH-CAR; dual CD19/CD20 and BCMA/CD38 tandem VHH-CARs).

## Paper-Reported Computational Results and Reference Anchors

**Primary Sources:** Berdeja et al. (*Lancet* 2021) cilta-cel biparatopic VHH-CAR; St. Jude AI-informed tandem CAR screening (2024–2025).

| Reference / Baseline | Metric / Anchor | Reported Scope / Value |
| --- | --- | --- |
| Cilta-cel (JNJ-4528) | Clinical VHH-CAR benchmark | Biparatopic tandem VHH-CAR targeting two distinct BCMA epitopes with high clinical remission rates |

Paper-reported values remain strictly separate from newly computed run outputs. Populate `benchmark/evaluation/task_005_tandem_vhh_car_orientation_and_linker_design/cross_run/` only after completed calculations produce comparable records.

## Metric Definitions and Comparison Rules

- Report Target A and Target B accessibility independently for every tandem configuration.
