# Benchmark Definition: thermo_ipdo_synthetic_pathway_mdf

- **Task:** `thermo_ipdo_synthetic_pathway_mdf` (`S`)
- **Verifier Type:** `deterministic_python`
- **Deterministic Check Spec:**
  `deterministic_python` — solve MDF LP for each of the 4 stoichiometric route matrices; assert Route D achieves the highest MDF (`~38.37 kJ/mol` within tolerance), check shadow prices (`> 0`) to confirm reported bottleneck reactions, and verify stoichiometric net balance to IPDO.

## Reference Data
- Held-out paper baselines and metrics: [references.md](../../reference_data/thermo_ipdo_synthetic_pathway_mdf/references.md)
