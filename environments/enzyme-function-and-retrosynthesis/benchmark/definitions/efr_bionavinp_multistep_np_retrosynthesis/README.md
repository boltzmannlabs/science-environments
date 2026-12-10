# Benchmark Definition: efr_bionavinp_multistep_np_retrosynthesis

- **Task:** `efr_bionavinp_multistep_np_retrosynthesis` (`M`)
- **Verifier Type:** `hybrid_python_plus_judge`
- **Deterministic Check Spec:**
  `hybrid_python_plus_judge` — Python parses multi-step synthesis trees (JSON), validates all intermediate/leaf SMILES via RDKit, verifies leaf precursors belong to the allowed building-block set, and recomputes solve rate, building-block hit rate, and pathway hit rate; judge grades biosynthetic plausibility and route parsimony in `REPORT.md`.

## Reference Data
- Held-out paper baselines and metrics: [references.md](../../reference_data/efr_bionavinp_multistep_np_retrosynthesis/references.md)
