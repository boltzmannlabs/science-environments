# Benchmark Definition: ecgem_gecko3_yeast8_heme_flux

- **Task:** `ecgem_gecko3_yeast8_heme_flux` (`M`)
- **Verifier Type:** `deterministic_python`
- **Deterministic Check Spec:**
  `deterministic_python` — load `ecYeast8` SBML/MAT/JSON model + submitted enzyme-capacity modifications in `cobrapy`; solve ecFBA LP; verify proteome pool constraint $\sum_i MW_i e_i \le P_{tot}$, check growth rate and heme flux (`mmol/gDW/h`), and verify top-5 bottleneck enzymes by shadow price / enzyme-usage fraction.

## Reference Data
- Held-out paper baselines and metrics: [references.md](../../reference_data/ecgem_gecko3_yeast8_heme_flux/references.md)
