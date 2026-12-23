# Reference Data (Evaluator-Only): cascade_transaminase_ldh_fdh_amination

> **Isolation Notice:** Never expose this file to the tested agent during execution.

- **Source:** Modular Whole-Cell / Multi-Enzyme Transaminase Cascades (2023), *ACS Sustainable Chemistry & Engineering*, DOI: `10.1021/acssuschemeng.3c03565`; coupled with *Lactobacillus delbrueckii* D-LDH kinetics (2021), *Bioengineered*, DOI: `10.1080/21655979.2021.1972781`.
- **Target / Dataset:** $\omega$-transaminase (`\omega`-TA) bioamination of biomass-derived aldehyde using L/D-alanine donor, coupled with lactate dehydrogenase (`LDH`) to pull thermodynamic equilibrium by reducing inhibitory pyruvate to lactate, and formate dehydrogenase (`FDH`) to regenerate NADH from formate.
- **In Silico Metrics & Acceptance Thresholds:** Aldehyde-to-amine conversion `>= 90%`; peak inhibitory pyruvate intermediate concentration `<= 5 mM`; NADH/NAD+ and total nitrogen/carbon mass-balance residuals `< 1e-6 M`; flux control coefficients ($C^J_{E_i}$) summing to `1.0 ± 1e-3` across TA, LDH, and FDH at steady-state/quasi-steady-state.
