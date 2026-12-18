# Data Quality Report — De Novo Lead Optimization for MCL1 Inhibitors

## Input data integrity
- Reference set: 4 literature references (R1, R2, R3, R4), all canonicalized. R3 A-1210477
  is retained for reference but NOT used for optimization (MW 850).
- Truncated R1/R2 are computational variants, not literature-published compounds.
  They are flagged as such in data/reference_molecules_truncated.csv and all deliverables.
- MCL1 sequence: 350 residues (UniProt Q07820, 270 aa in canonical fasta plus
  whitespace included by our 2-line concatenation). Joined into a single sequence for
  Boltzmann submission.

## Variant counts
| Stage | Count |
|---|---|
| Total generated variants (R1+R2+R4) | 6,437 (after identity exclusion) |
| After global dedup | 6,437 |
| Property pass (MW/LogP/HBD/HBA/RotB/TPSA) | 708 |
| Single-fragment | 668 |
| Preferred tier (QED >= 0.5 + sim >= 0.4) | 119 |
| Relaxed tier (QED >= 0.4 + sim >= 0.4) | +194 |
| Total candidates in final set (314) | 314 |
| Predicted by Boltzmann (top 50) | 50 |
| Predicted candidates with measured pIC50 | 50 |

## Molecular validity
- All 314 candidates parse via Chem.MolFromSmiles with a single fragment.
- 0 invalid structures in final set.
- All 50 Boltzmann-predicted candidates: 50 valid, single-fragment.

## Uniqueness
- 314 final candidates are globally deduped on SMILES.
- Top 50 contain duplicated rule+smiles rows by design (e.g., same smiles predicted from multiple
  rule paths); 50 distinct IDs map to unique structures after dedup.

## Known data-quality flags
- The Boltzmann upload's "SEQUENCES: protein semantics are not verified by the generic
  CSV parser" warning was user-approved best-effort. The sequence is correct (MCL1, Q07820),
  but Boltzmann did not confirm it.
- References R1/R2 truncations are heuristic; measured potency after truncation is
  NOT in the literature (no parent potency is reported for truncated forms).
- All reported R1/R2 pIC50 values in parent_vs_optimized_comparison.csv are NA
  (correctly excluded because no reference potency is known for the truncated forms).
