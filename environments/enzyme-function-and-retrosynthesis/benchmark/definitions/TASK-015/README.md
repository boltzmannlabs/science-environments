# Benchmark Definition: efr_graphec_active_site_and_ec

- **Task:** `efr_graphec_active_site_and_ec` (`S`)
- **Verifier Type:** `deterministic_python`
- **Deterministic Check Spec:**
  `deterministic_python` — parse GraphEC-AS residue probability arrays and EC prediction CSVs, verify residue indexing matches ESMFold PDBs, and recompute `AUPR`, `MCC`, `F1`, and EC multi-label `F1`; **anti-cheat gate:** verify input structures are apo ESMFold predictions (not experimental holo-PDBs containing co-crystallized ligands).

## Reference Data
- Held-out paper baselines and metrics: [references.md](../../reference_data/efr_graphec_active_site_and_ec/references.md)
