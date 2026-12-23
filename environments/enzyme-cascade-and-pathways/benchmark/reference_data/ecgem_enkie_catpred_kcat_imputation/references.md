# Reference Data (Evaluator-Only): ecgem_enkie_catpred_kcat_imputation

> **Isolation Notice:** Never expose this file to the tested agent during execution.

- **Source:** ENKIE (2024), *"ENKIE: a package for predicting enzyme kinetic parameter values and their uncertainties"*, *Bioinformatics*, DOI: `10.1093/bioinformatics/btae652`; CatPred (Boorla & Maranas, 2025), *"CatPred: a comprehensive framework for deep learning in vitro enzyme kinetic parameters"*, *Nature Communications*, DOI: `10.1038/s41467-025-57215-9`.
- **Target / Dataset:** Automated kinetic parameter ($k_{cat}$, $K_m$, $K_i$) imputation and uncertainty quantification across EC-annotated reactions in `iML1515` (*E. coli*) or `Yeast8` (*S. cerevisiae*) prior to ecGEM construction.
- **In Silico Metrics & Acceptance Thresholds:** `>= 95%` coverage of EC-annotated metabolic reactions with finite positive $k_{cat} > 0\text{ s}^{-1}$; held-out test-set $\log_{10}(k_{cat})$ RMSE `<= 0.90` and Pearson $r \ge 0.65$; 90% prediction-interval empirical coverage in `[85%, 95%]`; resulting ecGEM LP feasible (`growth > 0 h^-1`) under standard glucose minimal medium.
