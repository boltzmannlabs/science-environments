# Reference Data (Evaluator-Only): thermo_eg_assimilation_mdf_ecm

> **Isolation Notice:** Never expose this file to the tested agent during execution.

- **Source:** *"Multicriteria evaluation of ethylene glycol assimilation pathways"* (2022), *International Journal of Molecular Sciences* 23(19), 10997, DOI: `10.3390/ijms231910997`.
- **Target / Dataset:** Ethylene glycol (EG, PET-derived C2 feedstock) assimilation pathways—including $\beta$-hydroxyaspartate cycle (BHAC), synthetic acetyl-CoA (SACA) pathway, and glycerate/glyoxylate routes—supplying acetyl-CoA / central precursors for platform chemicals (e.g., muconic acid).
- **In Silico Metrics & Acceptance Thresholds:** MDF (`kJ/mol`) for each route (reproducing BHAC bottleneck MDF in `2.1–2.8 kJ/mol` vs. higher-MDF SACA); Enzyme Cost Minimization (ECM) total enzyme mass (`g_protein / (mmol/h)` or `mg/L` at unit flux) within `5%` of convex-optimization optimum; ATP/NAD(P)H net yield per mol EG.
