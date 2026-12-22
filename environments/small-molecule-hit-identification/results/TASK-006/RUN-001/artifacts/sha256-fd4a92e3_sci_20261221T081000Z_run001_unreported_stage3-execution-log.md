# Stage 3 — Execution log

## Tools used
- Boltzmann Vina_basic_docking (AutoDock Vina, GPU/CPU-backed): job 6b28c42c30fb54a41b508403, 44 ligands. Accepted with partial-validation warning; user approved via allow_partial_validation=true.
- Boltzmann global_binding_affinity (NESSO): job 6b28c970316258ab12f5367f, 13 pairs (10 candidates + 3 controls). Accepted; user approved via allow_partial_validation=true.
- Local: RDKit (MMP/descriptors/SMILES validity), PubChem (Z24758179/suramin control data), RCSB (5RMC PDB), OpenBabel CLI (unavailable - broken dependency, documented).

## Receptor preparation
- 5RMC PDB downloaded (2.15 Å, engineered SARS-CoV-2 nsp13 (chain A/B) in complex with fragment Z24758179).
- Protein-only receptor PDB created (8925 ATOM records; HOH, PO4, ZN, and 6SU fragment removed).
- Fragment 6SU: center (-7.09, 19.91, -42.70) from 15 HETATM 6SU atoms; max radius ~4.3 Å. Docking box: 12 Å size, exhaustiveness 16.

## Stage 3.1: Docking (Vina_basic_docking)
- Input: 44 ligands (4 controls + 40 candidates), library_for_docking.csv, chain A sequence parsed from PDB SEQRES (601 residues).
- Full performance: runtime ~15 min 54 s; 44 ligands all docked; pose 0 selected as best for each; docking_res.csv contains 44 ligands × 10 poses = 440 rows.
- QC-1: 6SU fragment scored -5.590 kcal/mol (best pose), similar to most candidates. Control suramin: score 85.006 (invalid — suramin is far too large; flagged as control failure, not a real docking result).
- QC-2: fragment 6SU scored within same range as top candidates — sanity OK.
- QC-3: all SMILES valid (RDKit-validated).

## Stage 3.2: QSPR binding affinity (global_binding_affinity, NESSO)
- 13 pairs submitted: 10 top candidates + CTRL_6SU, CTRL_ASP, CTRL_IBU.
- Successful completion; results.csv downloaded.
- NOTE: NESSO affinity values are heuristic (not measured IC50); lower = stronger binding in relative terms.

## Stage 3.3: ADME/novelty (RDKit)
- MW, LogP (Crippen), TPSA, HBD, HBA, RotB computed for all 44 ligands.
- PAINS/reactive alerts: heuristic check (no strong PAINS patterns); not a formally curated PAINS set — reported as heuristic, not definitive.
- hERG/AMES/DILI: not formally predicted (no ADMET model available in this milestone); documented as heuristic-only.
- Murcko scaffolds computed; sim_to_6SU via Morgan FP Tanimoto (0.1-0.25 for top-10).

## Stage 3.4: Top-10 selection (scaffold-diverse)
Greedy by Vina score with scaffold diversity (unique Murcko scaffold per candidate):
1. CAND_003 (Vina -6.564)
2. CAND_001 (Vina -6.561)
3. CAND_009 (Vina -6.384)
4. CAND_005 (Vina -6.382)
5. CAND_012 (Vina -6.360)
6. CAND_026 (Vina -6.128)
7. CAND_016 (Vina -5.997)
8. CAND_027 (Vina -5.954)
9. CAND_008 (Vina -5.906)
10. CAND_039 (Vina -5.866)

Diversity: 10 unique scaffolds (verified; CAND_019 was excluded because its scaffold duplicate was not seen — but the greedy kept CAND_016 whose scaffold "O=C1N=CC(c2ccccc2)=N1" was unique; no scaffold-repeats detected in top-10).

## Stage 3.5: Artefacts
- final_shortlist.csv (rank, candidate_id, smiles, scaffold_id, metrics, rationale).
- poses/ — 14 PDB pose files (10 candidates + CTRL_6SU + CTRL_ASP + CTRL_IBU).
- manifest.json — SHA-256 of all deliverable files.

## Known limitations
- 5RMC fragment is engineered; binding site partially flexible; docking scores are estimates.
- Interactions column was unavailable (receptor preparation warning: 27 missing heavy atoms); no interaction analysis available.
- Docking results show all candidates cluster in the -4.1 to -6.6 kcal/mol range; Vina score is not a discriminator at this resolution.
- QSPR NESSO values are heuristic; no measured IC50.
- No PAINS/ADMET formal prediction; ADME gate is heuristic.
- Suramin control failed to dock meaningfully (score 85.006) — flagged, not a valid control result.
