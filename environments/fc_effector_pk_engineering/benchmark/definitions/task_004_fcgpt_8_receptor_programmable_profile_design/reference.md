# Benchmark: FcGPT 8-Receptor Programmable Fc Profile Generation

**Task ID:** `task_004_fcgpt_8_receptor_programmable_profile_design`

**Task:** [FcGPT 8-Receptor Programmable Fc Profile Generation](../../../tasks/task_004_fcgpt_8_receptor_programmable_profile_design/task.md)

## Target and Published Comparison Scope

**Domain context:** Programmable multi-objective Fc receptor engineering. **Endpoint:** 8-receptor profile match accuracy (F1 / exact-profile match).

**Published dataset / anchor scope:** FcGPT 8-receptor deep mutational learning atlas (>400M yeast-displayed variants, ETH Zürich 2025/2026).

## Paper-Reported Computational Results and Reference Anchors

**Primary Sources:** Irvine, Stamkopoulos, Bikias, ..., Reddy (ETH Zürich, bioRxiv 2025/2026), *FcGPT*.

| Reference / Baseline | Metric / Anchor | Reported Scope / Value |
| --- | --- | --- |
| FcGPT (ETH Zürich 2025/2026) | Library & receptor scope | >400M Fc variants profiled across 8 human Fc receptors (FcγRI, IIA, IIB, IIIA, IIIB, FcRn) |

Paper-reported values remain strictly separate from newly computed run outputs. Populate `benchmark/evaluation/task_004_fcgpt_8_receptor_programmable_profile_design/cross_run/` only after completed calculations produce comparable records.

## Metric Definitions and Comparison Rules

- Report all 8 receptor predictions per candidate; never omit off-target receptors.
