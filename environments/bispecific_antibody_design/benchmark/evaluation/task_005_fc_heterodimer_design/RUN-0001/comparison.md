# TASK-005 Benchmark Comparison — RUN-0001

## Files
- `benchmark_comparison.csv` — source vs computed values
- This file — explanation

## Published reference values (source: Leaver-Fay et al. 2016)
- Interface RMSD range: 0.24–0.33 Å (backbone heavy atoms of 60 interface residues; source comparison set, not the four examples alone)
- Mean interface RMSD: 0.27 Å (same structural comparison set)
- Sidechain recovery: 14 of 20 non-Ala/non-Gly mutated sidechains within 20° chi1/chi2 (nine-structure source set)

## This run's computed values
- Crystal AB self-consistency RMSD (Kabsch CA + backbone heavy atoms of interface residues):
  - 7.8: 0.409 Å; 11.2: 0.581 Å; 20.8: 0.324 Å; 20.8.34: 0.439 Å
  - Mean of per-design means: 0.438 Å
- AB crystal interface count: 49-52 residues per design (source convention is 60 residues; deposited chains have limited coverage — actual source-era counts were computed over 60 interface residues, which this run approximates via contact threshold)
- Sidechain recovery: NOT computable here (no model-side data)
- Boltz2 model-vs-crystal interface RMSD (sequence-based heterodimer prediction vs observed crystal AB interface):
  - 20.8.34 (5DK0): 20.676 Å (51 residues)
  - 11.2 (5DJ0): 61.250 Å (49 residues)
  - 20.8 (5DJY): 35.318 Å (49 residues)

## Comparability
- Interface RMSD: RELATED_BASELINE. Both measure interface backbone/heavy-atom agreement for mapped (AB) Fc structures, but the published metric compares computational models vs crystals; this run compares the crystal against itself via Kabsch CA alignment. Not MATCHED_PROTOCOL.
- Sidechain recovery: NOT_COMPARABLE. Source metric requires design models (unavailable here). Observed crystal chi1/chi2 are recorded but not compared to any model.
- Assembly preference: NOT_COMPARABLE. AA/BB uncomputed; AB crystal interface observed.
- Boltz2 heterodimer prediction: NEGATIVE_RESULT. Boltz-2 sequence-based predictions for 11.2, 20.8 and 20.8.34 do not reproduce the crystal heterodimer interface (20-61 Å RMSD). The min inter-chain CA distance in Boltz2 models (6.1 Å) matches the crystal (6.0 Å), indicating chains are in contact, but the interface geometry is completely different. This is a genuine negative result: sequence-based structure prediction cannot reproduce these designed Fc heterodimer interfaces.

## Eligibility exclusions
- Non-interface mutations (252, 253) excluded from design-mutation set.
- 20.8 crystal chains stored as B=full Fc, A=partial; chain IDs are labeled by alphabetical order in output (chain_a_id/chain_b_id reflect what was stored).

## Provenance
- Source PDBs checksummed; results checksummed (see `provenance.json`).
- Boltz2 jobs: doc_ids 6b163f4c53fd646b9b79fc89, 6b16418ec6a4dbe3fbcf1101, 6b16442a0ad16cc086cefa21. Model PDBs saved in results/.