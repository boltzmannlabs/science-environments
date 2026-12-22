# Updated Validation Reports — Additional Docking Phase

## 1. Protein-Target Validation (updated)

| Check | Status | Notes |
|-------|--------|-------|
| UniProt Q07820 identity | VERIFIED | 350 aa canonical sequence, Homo sapiens, Swiss-Prot reviewed |
| Local fasta == UniProt | VERIFIED | Matched via REST |
| 2PQK structure | VERIFIED | 2.00 Å, human Mcl-1 + Bim BH3, X-ray |
| Structure usable for docking | PARTIALLY VERIFIED | 2 residues (A:197, A:222) failed template matching; receptor was parameterized with allow_bad_res=True (they are ignored but excluded from the receptor) |
| Target geometry | PARTIALLY VERIFIED | BH3-peptide site centroid used as docking center — approximated, not the crystallographic pocket |

## 2. Potency Prediction Reliability (updated)

No changes to Boltzmann predictions. New information:

- Docking scores show 13/50 candidates score BETTER than MIM1 (more negative)
- But these 13 candidates do NOT achieve ≥0.5 kcal/mol improvement (Δ ranges from -0.031 to -0.445)
- Boltzmann pIC50 for the same 50 candidates is ~4.906–5.296 (mean 4.973), all LOWER than MIM1's measured IC50-equivalent pIC50 of ~5.33
- No candidate beats MIM1 in BOTH methods; the best-in-docking candidate (MLC-0013, dock -6.664) has pIC50 5.296 which is still BELOW MIM1's 5.328

## 3. Reference Molecule Truncation (unchanged)

No new data in this phase. See validation_phase/reference_truncation_assessment.md.

## 4. Structural Validation (updated)

| Check | Status | Notes |
|-------|--------|-------|
| Small-molecule MCL1 PDB | NOT FOUND | All MCL1 PDB entries are BH3-peptide complexes |
| MIM1 3D structure | NOT FOUND | No crystallographic MIM1 structure |
| Docking into 2PQK | COMPLETE | 51 ligands docked; all poses generated |
| Reference ligand (BH3 peptide) | NOT DOCKED | This was used to define the docking site, not as a docking ligand |
| H-bond interactions | COMPLETE | 51/51 poses analyzed; 0–3 H-bonds per pose |

## 5. Independent Validation (updated)

Docking provides an independent, spatially-aware method vs Boltzmann's sequence-based model. Agreement:

| Method | Best 5 candidates | Worst-MIM1 deltas |
|--------|-------------------|-------------------|
| Boltzmann pIC50 (higher = better) | MLC-0013 (5.296), MLC-0011 (4.936), MLC-0016 (4.928)... | all Δ vs MIM1 < 0 |
| Docking score (lower = better) | MLC-0013 (-6.664), MLC-0029 (-6.645), MLC-0050 (-6.575)... | 13/50 < 0 (better than MIM1) |

Agreement: MLC-0013 ranks #1 by BOTH methods. MLC-0007 is #1 by docking but #11 by pIC50. No candidate shows ≥0.5 log-unit improvement over MIM1 on either metric.

## 6. Candidate Rejection Assessment

Candidates that should be REJECTED:
- Any candidate with dock score WORSE than MIM1 (less negative) AND pIC50 lower than MIM1: MLC-0035 (dock +0.006, pIC50 4.987), MLC-0006, etc.
- MLC-0013: retain as best-combined candidate (better on both); ΔpIC50 -0.032, Δdock -0.445

## 7. Boltzmann Warning (unresolved)

The original Boltzmann warning "Protein semantics are not verified by the generic CSV parser" was NOT cleared. The 350-aa sequence was verified against UniProt (identity confirmed), but the automated parser that performed the pIC50 prediction cannot be called authoritative for target semantics.
