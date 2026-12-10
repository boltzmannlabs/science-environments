# Benchmark Definition: efr_care_creep_reaction_to_ec

- **Task:** `efr_care_creep_reaction_to_ec` (`M`)
- **Verifier Type:** `hybrid_python_plus_judge`
- **Deterministic Check Spec:**
  `hybrid_python_plus_judge` — Python parses ranked retrieval JSONL (`rxn_id, ranked_ecs, scores`), validates canonical reaction SMILES via RDKit, recomputes `Hit@1`, `Hit@3`, `Hit@10`, and `MRR`, and enforces zero test-reaction leakage; judge grades cross-modal error analysis across EC 1–6 in `REPORT.md`.

## Reference Data
- Held-out paper baselines and metrics: [references.md](../../reference_data/efr_care_creep_reaction_to_ec/references.md)
