# Structural Validation — Feasibility Assessment

## MCL1 protein structures available (UniProt cross-references)

The UniProt entry Q07820 lists many PDB cross-references, including:
- 2KBW (NMR, solution, of human Mcl-1 in complex with Bid BH3)
- 2MHS (NMR, solution)
- 2NL9, 2NLA (X-ray)
- 2PQK (X-ray, human Mcl-1 in complex with Bim BH3)
- 3D7V, 3IO9, 3KJ0, 3KJ1, 3KJ2, 3KZ0, 3MK8, 3PK1, 3TWU, 3WIX, 3WIY
- 4BPI, 4BPJ, 4HW2-4, 4OQ5, 4OQ6, 4WGI..., 4ZBF..., 5C3F, 5C6H, 5FDO...
- 6B4L, 6B4U, 6BW2, 6BW8, 6FS0, 6MBD... 9PQ5-7, 8AV9, 8EKX
  (All X-ray structures of human Mcl-1 in complex with Bid/Bim BH3
  peptides — NO small-molecule inhibitor complexes)

Notably, **NO PDB structure of human MCL1 bound to a small molecule** is
presently available. The MCL1 PDB entries are all BH3-peptide co-complex
structures, not small-molecule IC50-active compounds.

- MIM1 — the first (and currently the most-used) selective human MCL1
  inhibitor — has NO available PDB structure in the reviewed literature.
  It has no published 3D structure and no 3D PDB annotation.
- S63845 (R1) and S64315 (R2) — both selective MCL1 inhibitors — also have
  no published PDB structures.
- A-1210477 (R3) — no PDB structure.

## Ligand structures available

- The reference molecules are available as SMILES in the workspace.
- Boltzmann global_ic50 does NOT return 3D binding poses; it is a global
  QSPR prediction.

## Feasibility assessment

A rigorous docking-based structural validation cannot be performed with
the tools available in this session. The missing infrastructure:

- No docking software is installed (no AutoDock Vina, Smina, GOLD, or
  Open Babel-based docking pipeline).
- No PDB structure of MCL1 + small molecule is available. We would have to
  place the candidates in a BH3-bound pose — but that is NOT the
  biologically relevant binding state for MIM1/S63845/etc.
- No 3D-conformer generation / embedding is available for the ligands.
- No protein-ligand interaction analysis tools are available.

## Completed calculations (this validation phase)

1. **Descriptor-level structural validation**: RDKit-based descriptor
   computation for the top 10 candidates vs the MIM1 reference
   (ECFP4 Tanimoto, MW, HBA, HBD, RotB, TPSA, QED). See
   `validation_phase/structural_validation_descriptors.csv`.
2. **SMILES uniqueness check**: all 50 predicted candidates have distinct
   canonical SMILES; they are 50 unique structures.
3. **Reference identity check**: MIM1's canonical SMILES is distinct from all
   50 candidates; no candidate is a duplicate of the parent reference.
4. **2D fingerprint comparison**: top candidates have ECFP4 similarity
   0.448 – 0.679 vs MIM1.

## Proposed analyses NOT performed

- Docking poses for MLC-0013 (best candidate) — NOT possible without docking
  software.
- Binding-pocket interaction analysis (H-bond, hydrophobic contact) — NOT
  possible without a known docked structure.
- Free-energy calculation (FEP/MM-PBSA) — NOT possible without docked
  structures or FEP software.
- Protein conformation sampling (wild-type vs mutant vs apo vs ligand-bound)
  — NOT possible without protein structure input.

## What would enable structural validation

- Installation of AutoDock Vina / Smina (or equivalent) and a suitable MCL1
  PDB structure
- The availability of a small-molecule-MCL1 PDB structure (none exists)
- A docked pose of the reference MIM1 (no public PDB pose)
- A docked pose of MLC-0013 (best candidate)
- An interaction analysis: H-bond to the hinge, hydrophobic contact, etc.

## Verdict

- Structural validation is **not feasible in this session** for binding
  poses or interactions.
- Completed calculations: descriptor-level structural analysis only
  (ECFP4 Tanimoto similarity, descriptor table).
- Proposed analyses: docking, free-energy, interaction analysis — all
  out-of-scope.
- The best-ranked candidate (MLC-0013) should NOT be assumed to bind to the
  MCL1 BH3-binding groove based on this analysis alone. The Boltzmann
  prediction is the ONLY affinity evidence, and it shows the candidate is
  slightly worse than the MIM1 reference.
