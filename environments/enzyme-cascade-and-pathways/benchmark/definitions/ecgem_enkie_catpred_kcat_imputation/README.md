# Benchmark Definition: ecgem_enkie_catpred_kcat_imputation

- **Task:** `ecgem_enkie_catpred_kcat_imputation` (`S`)
- **Verifier Type:** `deterministic_python`
- **Deterministic Check Spec:**
  `deterministic_python` — check schema, positivity, and EC-mapping completeness of imputed parameter table; recompute $\log_{10}(k_{cat})$ RMSE, Pearson $r$, and uncertainty calibration on held-out ground-truth split; load parameterized ecGEM into `cobrapy` and assert LP optimal status and positive growth.

## Reference Data
- Held-out paper baselines and metrics: [references.md](../../reference_data/ecgem_enkie_catpred_kcat_imputation/references.md)
