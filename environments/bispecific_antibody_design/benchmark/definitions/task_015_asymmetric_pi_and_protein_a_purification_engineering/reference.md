# Benchmark: Asymmetric Fc Protein A Ablation and pI Engineering for Bispecific Homodimer Removal

**Task ID:** `task_015_asymmetric_pi_and_protein_a_purification_engineering`

**Task:** [Asymmetric Fc Protein A Ablation and pI Engineering for Bispecific Homodimer Removal](../../../tasks/task_015_asymmetric_pi_and_protein_a_purification_engineering/task.md)

## Target and Published Comparison Scope

**Targets:** Human IgG1/IgG4 Fc CH3–Protein A & FcRn interfaces + framework surface pI. **Format:** Asymmetric bispecific IgG (Arm A vs. Arm B).

**Published dataset / anchor scope:** Tustian et al. (Regeneron, *mAbs* 2016, H435R/Y436F) + Sampei et al. (Chugai, *PLOS ONE* 2013, emicizumab delta-pI).

## Paper-Reported Computational Results and Reference Anchors

**Primary Sources:** Tustian et al., *mAbs* 8:828 (2016); Sampei et al., *PLOS ONE* 8:e57479 (2013).

| Reference / Baseline | Metric / Anchor | Reported Scope / Value |
| --- | --- | --- |
| H435R/Y436F (Tustian 2016) | Clinical Protein A differential | Abolishes Protein A binding on one Fc arm while preserving FcRn half-life in vivo |
| Emicizumab delta-pI (Sampei 2013) | Clinical IEX separation | Engineered ~0.5–1.0 pI separation between FIXa and FX arms for clean homodimer removal |

Published reference values remain strictly separate from newly computed measurements. Populate `benchmark/evaluation/task_015_asymmetric_pi_and_protein_a_purification_engineering/cross_run/` only after completed calculations produce comparable run results.

## Metric Definitions and Comparison Rules

- Always evaluate Protein A ablation and FcRn retention jointly on the exact same structural model.
