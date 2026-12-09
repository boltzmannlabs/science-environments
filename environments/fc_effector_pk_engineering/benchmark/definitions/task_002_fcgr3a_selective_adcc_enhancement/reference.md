# Benchmark: FcγRIIIA-Selective ADCC Enhancement Over FcγRIIB and FcγRIIIB

**Task ID:** `task_002_fcgr3a_selective_adcc_enhancement`

**Task:** [FcγRIIIA-Selective ADCC Enhancement Over FcγRIIB and FcγRIIIB](../../../tasks/task_002_fcgr3a_selective_adcc_enhancement/task.md)

## Target and Published Comparison Scope

**Domain context:** Human IgG1 Fc – FcγRIIIA / FcγRIIB / FcγRIIIB selectivity engineering. **Endpoint:** FcγRIIIA affinity gain + FcγRIIIA/FcγRIIB and FcγRIIIA/FcγRIIIB selectivity ratios.

**Published dataset / anchor scope:** Lazar et al. (2006) S239D/I332E + FcGPT 8-receptor DMS dataset (Reddy Lab 2025/2026).

## Paper-Reported Computational Results and Reference Anchors

**Primary Sources:** Lazar et al., *PNAS* 103:4005 (2006, PMID: 16537476); Irvine et al., *FcGPT* (bioRxiv 2025/2026).

| Reference / Baseline | Metric / Anchor | Reported Scope / Value |
| --- | --- | --- |
| Lazar et al. (2006) S239D/I332E | ADCC benchmark | Strong FcγRIIIA enhancement (>100-fold ADCC potency); also increases FcγRIIB |
| FcGPT (2025/2026) | Selective FcγRIIIA+/IIIB- | Demonstrates programmable separation of >95%-identical FcγRIIIA vs. FcγRIIIB |

Paper-reported values remain strictly separate from newly computed run outputs. Populate `benchmark/evaluation/task_002_fcgr3a_selective_adcc_enhancement/cross_run/` only after completed calculations produce comparable records.

## Metric Definitions and Comparison Rules

- Never claim cellular ADCC efficacy from FcγRIIIA interface scoring alone.
