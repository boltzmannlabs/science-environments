# Reference Data (Evaluator-Only): ecgem_geckopy3_ecoli_thermo_proteomics

> **Isolation Notice:** Never expose this file to the tested agent during execution.

- **Source:** Carrasco Muriel, Long & Sonnenschein (2023), *"Simultaneous application of enzyme and thermodynamic constraints to metabolic models using an updated Python implementation of GECKO"*, *Microbiology Spectrum* 11(6), e01705-23, DOI: `10.1128/spectrum.01705-23`.
- **Target / Dataset:** *E. coli* `eciML1515` parameterized with quantitative proteomics data and simultaneous thermodynamic constraints (`pytfa`), using MILP relaxation to resolve infeasible enzyme-bound clashes across carbon sources.
- **In Silico Metrics & Acceptance Thresholds:** Relative growth-rate prediction error `|mu_pred - mu_exp| / mu_exp <= 15%` across tested conditions; overflow acetate secretion flux (`mmol·gDW^-1·h^-1`) accurately reproduced at high glucose uptake; MILP proteomics relaxation resolves zero-growth infeasibility with minimal L1/cardinality relaxation (`<= 10%` of measured enzymes relaxed); all active reactions satisfy thermodynamic directionality ($\Delta_r G' \cdot v_r \le 0$).
