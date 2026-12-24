# Benchmark Definition: ecgem_geckopy3_ecoli_thermo_proteomics

- **Task:** `ecgem_geckopy3_ecoli_thermo_proteomics` (`M`)
- **Verifier Type:** `deterministic_python`
- **Deterministic Check Spec:**
  `deterministic_python` — run `geckopy 3.0` + `pytfa` MILP relaxation on the `eciML1515` proteomics dataset; verify LP/MILP solver optimality, growth-rate relative error `<= 0.15`, acetate overflow flux (`> 0` at high glucose), relaxation count/L1 norm, and zero thermodynamic sign violations.

## Reference Data
- Held-out paper baselines and metrics: [references.md](../../reference_data/ecgem_geckopy3_ecoli_thermo_proteomics/references.md)
