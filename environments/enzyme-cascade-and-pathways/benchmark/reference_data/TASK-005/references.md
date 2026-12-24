# Reference Data (Evaluator-Only): cascade_molnupiravir_rk_kinase_ode

> **Isolation Notice:** Never expose this file to the tested agent during execution.

- **Source:** McIntosh et al. (2021), *"Engineered Ribosyl-1-Kinase Enables Concise Synthesis of Molnupiravir, an Antiviral for COVID-19"*, *ACS Central Science*, DOI: `10.1021/acscentsci.1c00608`.
- **Target / Dataset:** 3-enzyme + cofactor-recycling in vitro cascade (engineered ribosyl-1-kinase + uridine phosphorylase + pyruvate oxidase / acetate kinase ATP- & phosphate-recycling module) converting 5-isobutyryl-D-ribose and uracil/N4-hydroxycytidine to molnupiravir intermediate.
- **In Silico Metrics & Acceptance Thresholds:** ODE batch substrate conversion `>= 90%`; ATP/ADP and inorganic phosphate mass-balance residual `< 1e-6 M` over 24 h integration; space-time yield (STY) `>= 2.0 g·L^-1·h^-1`; peak ribose-1-phosphate (R1P) intermediate concentration within non-inhibitory bounds (`<= 50 mM`).
