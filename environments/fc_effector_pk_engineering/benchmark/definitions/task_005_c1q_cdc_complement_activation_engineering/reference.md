# Benchmark: C1q Binding and Hexamerization-Driven CDC Engineering

**Task ID:** `task_005_c1q_cdc_complement_activation_engineering`

**Task:** [C1q Binding and Hexamerization-Driven CDC Engineering](../../../tasks/task_005_c1q_cdc_complement_activation_engineering/task.md)

## Target and Published Comparison Scope

**Domain context:** Complement-dependent cytotoxicity (CDC) enhancement or ablation. **Endpoint:** Fc–C1q interface energy and Fc–Fc hexamerization propensity.

**Published dataset / anchor scope:** Diebolder et al. (*Science* 2014) hexamerization + Moore et al. (*mAbs* 2010) C1q-enhanced Fc panels.

## Paper-Reported Computational Results and Reference Anchors

**Primary Sources:** Diebolder et al., *Science* 343:1260 (2014); Moore et al., *mAbs* 2:181 (2010).

| Reference / Baseline | Metric / Anchor | Reported Scope / Value |
| --- | --- | --- |
| E345R / E430G / S440Y (RGY) | Hexamerization benchmark | Enhances on-target IgG hexamerization and potent C1q/CDC recruitment |
| K326W / E333S | Direct C1q interface | Increases C1q affinity directly at CH2 binding site |

Paper-reported values remain strictly separate from newly computed run outputs. Populate `benchmark/evaluation/task_005_c1q_cdc_complement_activation_engineering/cross_run/` only after completed calculations produce comparable records.

## Metric Definitions and Comparison Rules

- Keep direct C1q-affinity mutations and Fc–Fc hexamerization mutations in separate mechanistic columns.
