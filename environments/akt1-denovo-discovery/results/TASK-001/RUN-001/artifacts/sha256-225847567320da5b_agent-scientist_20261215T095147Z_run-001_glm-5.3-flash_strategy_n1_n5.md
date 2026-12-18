# Research Strategy — Independent De Novo Molecular Discovery Against AKT1

**Task:** independent_akt1_denovo_discovery
**Target:** Human AKT1 (Protein Kinase B alpha), ChEMBL: CHEMBL4282
**Date:** 2026-12-15
**Output directory:** independent_akt1_denovo_discovery_20261215/

## Scientific objectives

Generate novel, chemically valid, drug-like small molecules and evaluate
them for predicted AKT1 inhibitory potential, with explicit attention to
novelty and structural diversity — not reproduction of known inhibitors.

## Strategy

1. **Data collection.** Fetch AKT1 (CHEMBL4282) bioactivity records from the
   ChEMBL web API (all 10,667 activities for this target; 6,369 with
   pChEMBL ≥ 0). Keep activity metadata; fetch canonical SMILES for the
   ~6,792 unique molecules for reference/novelty comparisons.
2. **Hypothesis generation** (hypothesis_generation.md).
3. **De novo generation.** Constraint-aware grammar/combinatorial
   generation using curated kinase ATP-site pharmacophore fragments
   (hinge-mimetic cores, linkers, caps), assembled atom-by-atom and
   sanitized with RDKit. Every candidate is validated (Chem.SanitizeMol);
   failures are recorded, not faked.
4. **Descriptor filtering.** MW 150–500, heavy atoms 15–45, HBD 0–5, HBA
   0–10, LogP 0–5, RotB 0–10, TPSA 20–140 Å², QED ≥ 0.5, Lipinski/Veber,
   formal charge 0.
5. **Validity/uniqueness/novelty.** Exact-structure deduplication; Tanimoto
   similarity (Morgan 2D fingerprints) vs ChEMBL AKT1-active references;
   Murcko scaffold diversity.
6. **Target activity.** Train a simple, calibrated classifier on ChEMBL
   pChEMBL ≥ 6 (actives) vs < 6 (inactives) using RDKit fingerprints and
   descriptors; report predicted probability and predicted pIC₅₀ as
   clearly-labeled computational predictions, NOT experimental values.
7. **Target interaction.** If a docking engine is available in the
   environment, redock the cognate reference ligand (PDB 1K I6 lineage,
   1ki6.pdb + 1ki6_lig.sdf) and score shortlisted candidates; otherwise
   report docking as not executed.
8. **Final ranking & report.** Molecule-level evidence and prioritized
   shortlist with full provenance; do not inflate novelty.

## Feasibility notes

- The prior partial investigation produced only 89 top-k molecules and did
  not reach 10,000 raw samples. This independent run aims for ≥ 10,000 raw
  samples in the generated set, with honest reporting of the count if
  constrained.
- Docking engine availability is the main open question; a redocking
  control must pass (RMSD ≤ 2.0 Å) before candidate docking scores are
  interpreted.
