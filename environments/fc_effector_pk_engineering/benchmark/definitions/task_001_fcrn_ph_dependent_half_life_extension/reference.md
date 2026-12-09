# Benchmark: pH-Dependent FcRn Binding for Half-Life Extension (YTE / LS Benchmark)

**Task ID:** `task_001_fcrn_ph_dependent_half_life_extension`

**Task:** [pH-Dependent FcRn Binding for Half-Life Extension (YTE / LS Benchmark)](../../../tasks/task_001_fcrn_ph_dependent_half_life_extension/task.md)

## Target and Published Comparison Scope

**Domain context:** IgG1 Fc – human FcRn recycling interface (His310/His435 pH switch). **Endpoint:** pH 6.0 FcRn affinity gain vs. pH 7.4 dissociation preservation (ddG_pH6 - ddG_pH7.4).

**Published dataset / anchor scope:** Dall'Acqua et al. (2006) YTE + Zalevsky et al. (2010) LS + FcGPT FcRn DMS profiles.

## Paper-Reported Computational Results and Reference Anchors

**Primary Sources:** Dall'Acqua et al., *J Biol Chem* 281:23514 (2006, PMID: 16793771); Zalevsky et al., *Nat Biotechnol* 28:157 (2010); Irvine et al. *FcGPT* (bioRxiv 2025/2026).

| Reference / Baseline | Metric / Anchor | Reported Scope / Value |
| --- | --- | --- |
| YTE (M252Y/S254T/T256E) | Clinical benchmark | ~10-fold FcRn affinity gain at pH 6.0; ~3–4x human half-life extension; slight CH2 Tm drop |
| LS (M428L/N434S) | Clinical benchmark | ~11-fold FcRn affinity gain at pH 6.0; improved thermal stability vs. YTE |

Paper-reported values remain strictly separate from newly computed run outputs. Populate `benchmark/evaluation/task_001_fcrn_ph_dependent_half_life_extension/cross_run/` only after completed calculations produce comparable records.

## Metric Definitions and Comparison Rules

- Both pH 6.0 and pH 7.4 calculations must be reported side-by-side for every variant.
