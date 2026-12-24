# Benchmark Definition: efr_enzymemap_balanced_atom_mapping

- **Task:** `efr_enzymemap_balanced_atom_mapping` (`S`)
- **Verifier Type:** `deterministic_python`
- **Deterministic Check Spec:**
  `deterministic_python` — parse mapped reaction SMILES (`reactants>>products`), run RDKit element-wise atom conservation check, verify bijective atom-map indices across both sides, and compare extracted bond-change graph against ground truth; **anti-cheat gate:** reject unbalanced or unmapped reactions.

## Reference Data
- Held-out paper baselines and metrics: [references.md](../../reference_data/efr_enzymemap_balanced_atom_mapping/references.md)
