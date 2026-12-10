# Benchmark Definition: cascade_cellobiose_phosphorylase_moo

- **Task:** `cascade_cellobiose_phosphorylase_moo` (`M`)
- **Verifier Type:** `deterministic_python`
- **Deterministic Check Spec:**
  `deterministic_python` — re-integrate the viscosity-coupled ScP–CbP ODE system for every submitted Pareto solution; verify `Pi + G1P` conservation `< 1e-6 M`, cellobiose titer `>= 100 g/L`, non-dominance of the returned front, and recompute hypervolume against reference nadir/ideal points.

## Reference Data
- Held-out paper baselines and metrics: [references.md](../../reference_data/cascade_cellobiose_phosphorylase_moo/references.md)
