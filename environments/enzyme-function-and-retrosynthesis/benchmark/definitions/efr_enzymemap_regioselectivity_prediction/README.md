# Benchmark Definition: efr_enzymemap_regioselectivity_prediction

- **Task:** `efr_enzymemap_regioselectivity_prediction` (`S`)
- **Verifier Type:** `deterministic_python`
- **Deterministic Check Spec:**
  `deterministic_python` — parse predicted major regioisomer SMILES and site scores, canonicalize with RDKit (preserving regio/stereochemistry), recompute binary regioselectivity accuracy and `Top-1` match; **anti-cheat gate:** verify all candidate regioisomers share the exact molecular formula of the ground-truth product.

## Reference Data
- Held-out paper baselines and metrics: [references.md](../../reference_data/efr_enzymemap_regioselectivity_prediction/references.md)
