# Benchmark: Cross-Platform Fc CH3 Heterodimerization Benchmark (Electrostatic Steering vs. Azymetric ZW1 vs. DuoBody cFAE)

**Task ID:** `task_007_electrostatic_steering_and_azymetric_ch3_comparison`

**Task:** [Cross-Platform Fc CH3 Heterodimerization Benchmark (Electrostatic Steering vs. Azymetric ZW1 vs. DuoBody cFAE)](../../../tasks/task_007_electrostatic_steering_and_azymetric_ch3_comparison/task.md)

## Target and Published Comparison Scope

**Targets:** Human IgG1 Fc CH3–CH3 dimerization interface (EU 341–447). **Format:** IgG1 Fc CH3 homodimer (AA, BB) vs. heterodimer (AB) states.

**Published dataset / anchor scope:** Gunasekaran et al. (*JBC* 2010), Moore/Von Kreudenstein et al. (*mAbs* 2013, ZW1), Labrijn et al. (*PNAS* 2013, DuoBody).

## Paper-Reported Computational Results and Reference Anchors

**Primary Sources:** Gunasekaran et al., *J Biol Chem* 285:19637 (2010); Von Kreudenstein / Moore et al., *mAbs* 5:646 (2013); Labrijn et al., *PNAS* 110:5145 (2013).

| Reference / Baseline | Metric / Anchor | Reported Scope / Value |
| --- | --- | --- |
| Electrostatic Steering (Gunasekaran 2010) | Charge-swap CH3 | Attractive AB / repulsive AA & BB electrostatics (>95% heterodimer) |
| Azymetric ZW1 (Von Kreudenstein 2013) | Purity & CH3 Tm | >95% heterodimer purity with WT-like CH3 Tm (~81.5 deg C) |
| DuoBody cFAE (Labrijn 2013) | K409R × F405L | >95% bispecific assembly via controlled redox Fab-arm exchange |

Published reference values remain strictly separate from newly computed measurements. Populate `benchmark/evaluation/task_007_electrostatic_steering_and_azymetric_ch3_comparison/cross_run/` only after completed calculations produce comparable run results.

## Metric Definitions and Comparison Rules

- Score AB, AA and BB states identically for every platform and report all three raw energies alongside ddG_het.
