# Benchmark Definition: efr_retrobiocat_cascade_planning

- **Task:** `efr_retrobiocat_cascade_planning` (`M`)
- **Verifier Type:** `hybrid_python_plus_judge`
- **Deterministic Check Spec:**
  `hybrid_python_plus_judge` — Python parses cascade route JSON, checks RDKit SMILES validity and heavy-atom balance per step, verifies assigned enzyme class (`KRED`/`TA`/`IRED`/`ERED`) matches functional-group transformation rules, and computes solve rate & `Hit@3`; judge evaluates cofactor-recycling compatibility and stereochemical selectivity in `REPORT.md`.

## Reference Data
- Held-out paper baselines and metrics: [references.md](../../reference_data/efr_retrobiocat_cascade_planning/references.md)
