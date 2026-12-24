# Benchmark Definition: efr_easifa_mcsa_active_site_localization

- **Task:** `efr_easifa_mcsa_active_site_localization` (`M`)
- **Verifier Type:** `hybrid_python_plus_judge`
- **Deterministic Check Spec:**
  `hybrid_python_plus_judge` — Python parses per-protein binary/probability residue masks, verifies `len(mask) == len(sequence)`, recomputes residue-level Precision, Recall, F1, MCC, and IoU against M-CSA ground truth, and checks reaction SMILES validity; judge evaluates mechanistic active-site failure cases in `REPORT.md`.

## Reference Data
- Held-out paper baselines and metrics: [references.md](../../reference_data/efr_easifa_mcsa_active_site_localization/references.md)
