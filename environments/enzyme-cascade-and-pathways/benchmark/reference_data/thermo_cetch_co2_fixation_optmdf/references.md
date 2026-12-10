# Reference Data (Evaluator-Only): thermo_cetch_co2_fixation_optmdf

> **Isolation Notice:** Never expose this file to the tested agent during execution.

- **Source:** Scheffen et al. (2021), *"A new-to-nature carboxylation module to improve natural and synthetic CO2 fixation"*, *Nature Catalysis*, DOI: `10.1038/s41929-020-00557-y`; Taha, Patón & Rodríguez (2025), *mSystems*, DOI: `10.1128/msystems.01274-24`; von Kamp & Klamt (2020), *ACS Synth. Biol.*, DOI: `10.1021/acssynbio.9b00434`.
- **Target / Dataset:** Synthetic 17-reaction CETCH cycle (crotonyl-CoA/ethylmalonyl-CoA/hydroxybutyryl-CoA) and engineered glycolyl-CoA carboxylase variants coupled with ATP/NADPH regeneration modules for in vitro $\text{CO}_2$ fixation to glyoxylate/malate.
- **In Silico Metrics & Acceptance Thresholds:** OptMDFpathway LP feasibility with strictly positive cycle MDF (`MDF >= 1.0 kJ/mol`); exact ATP and NADPH stoichiometry per fixed $\text{CO}_2$ (`0` cofactor imbalance across closed cycle + regeneration module); bottleneck carboxylation/reduction $\Delta_r G'$ (`kJ/mol`) and sensitivity to $\text{pCO}_2$ / bicarbonate concentration.
