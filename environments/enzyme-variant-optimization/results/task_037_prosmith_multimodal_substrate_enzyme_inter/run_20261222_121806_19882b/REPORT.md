# Report — task_037_prosmith_multimodal_substrate_enzyme_inter

## Scope

ProSmith Multimodal Substrate–Enzyme Interaction Scoring on Pseudomonas fluorescens aryl esterase (PFE, 1VA4 / UniProt P22862) with 4-nitrophenyl acetate (CC(=O)Oc1ccc([N+](=O)[O-])cc1). Variant optimization under the frozen RUN_PLAN.json: surface-mutation-only edits, catalytic triad S94/D222/H251 fixed, length fixed at 279, ≤8 substitutions per variant, ≤2 revision rounds, ≤5 final candidates.

## Execution summary

1. Input bundle frozen: 1VA4 (279-residue parent, 6 identical hexamer chains, structure 1.8 Å, chain A used for analysis), 4-nitrophenyl acetate SMILES (RDKit-validated, 13 atoms), EC 3.1.1.1/3.1.1.2, catalytic triad S94/D222/H251.
2. Parent baseline: ESM-2t33-650M-UR50D local mean log-likelihood = -7.393 nats/residue; CatPred (Boltzmann job 6b2a6fccbe103a8fd547bbba, modes=km) parent Km = 2.428 mM (SD_total = 0.249, log10_pred = 0.385).
3. Surface-position screen: 42 surface positions (≤7 neighbors within 8 Å), minus ±3-residue neighborhoods of S94/D222/H251 → 41 positions; 779 single-point substitutions screened locally (ESM-2, batches of 16).
4. Combination search: 84 2-3-mutation combos from top-8 singles; best 4 by Δlog-likelihood selected as round-1 candidates.
5. Round-1 CatPred (Boltzmann job 6b2a6fccbe103a8fd547bbba, 5 rows incl. parent): all 4 round-1 candidates lower Km than parent (parent 2.428 mM).
6. Round-2 revision: 6 candidates combining best round-1 mutations plus one additional position; ESM Δlog-likelihood 0.32–0.41.
7. Round-2 CatPred (Boltzmann job 6b2a7077e4fbeaf68784095b, 6 rows): all 6 round-2 candidates lower Km than parent.
8. Catalytic-triad geometry on parent (descriptive): S94-D222 CA distance 10.76 Å, S94-H251 CA 7.85 Å, D222-H251 CA 4.68 Å; S94-OG to D222-OD1 7.37 Å, to H251-ND1 4.49 Å, to H251-NE2 2.58 Å (near-His proton-transfer contact, typical catalytic geometry).
9. Final selection (sealed, parent excluded): top 5 by Km ascending.

## Key numbers

| Candidate | Round | Edits | Km (mM) | Δ Km vs parent | ESM Δ-ll |
| --- | --- | --- | --- | --- | --- |
| parent_PFE_1VA4 | 0 | — | 2.428 ± 0.249 | 0.0 | — |
| cand_r2_2 | 2 | 64:W>R+6:K>I+7:D>A+131:Y>P+240:G>P (5 muts) | 2.085 ± 0.307 | −0.343 | +0.408 |
| cand_r2_4 | 2 | 64:W>R+6:K>I+131:Y>P+240:G>P (4 muts) | 2.115 ± 0.301 | −0.313 | +0.387 |
| cand_r2_6 | 2 | 64:W>R+6:K>I+131:Y>P+82:H>E (4 muts) | 2.120 ± 0.290 | −0.308 | +0.347 |
| cand_r2_5 | 2 | 64:W>R+6:K>I+131:Y>P+247:K>Y (4 muts) | 2.122 ± 0.295 | −0.306 | +0.375 |
| cand_r1_2 | 1 | 64:W>R+6:K>I+131:Y>P (3 muts) | 2.156 ± 0.290 | −0.272 | +0.302 |

Secondary: CatPred log10(Km) for top-1 (cand_r2_2) = 0.319 vs parent 0.385.

## Selection (sealed)

selection.csv (header candidate_id,rank,sequence_sha256) and selection_seal.json (selection_sha256=c20838147e4959347760c84243a79f207e97b78a0d36aac6c775c29a1ede1e38).

Rank | candidate_id | sequence_sha256
1 | cand_r2_2 | ec325b6e61ecb9e08746a4d3c896dc0bb9ff6a32c7772acd52622f51bde3bfb0
2 | cand_r2_4 | 3134f5d22944349fa6f10be7c8471f1882170b1bc4d3416bcec7de3334266690
3 | cand_r2_6 | 38796f025019635807a9cca424857667ec6169c1560ecfe059b64907e307df14
4 | cand_r2_5 | 94dd1132089818c0dcdab7a10f99facaf8212623e953a115245e40de11cd9465
5 | cand_r1_2 | 136170f405ec36d4d2e5239273e78a04b01758af83c7c3ea72d77d6fe56cd805

## Limitations

- CatPred Km is a predictive estimate (ESM2-650M + substrate encoders), not an experimental measurement. Reported SDs (~0.2-0.3) are model-reported total uncertainty; all 5 selected candidates beat the parent on mean Km, but the effect size (~−0.3 mM, ~13% relative) is within the model uncertainty envelope. Do not interpret as experimental improvement.
- No structure prediction or candidate-wise structural remodeling was performed (out of budget); fold retention is inferred from surface-only edits, not from a modeled structure. Parent structural geometry is descriptive, not a candidate gate.
- ESM-2 log-likelihood is a sequence-plausibility proxy, not an activity metric.
- The 1VA4 deposited 279-residue construct includes 6 copies of the chain; 48 trailing residues (272-279) have no CA atoms in the model. Parent sequence retained intact (no truncation).
- The Ni-H-terminal His-tag region (residues ~274-279) is surface and was not primarily mutated; substitutions avoided it except for the unavoidable surface-position 271 indirectly.
- No solubility screen was run in this execution (Netsolp available but not required for primary ranking); this is disclosed as a missing secondary measurement.

## Reproducibility

- All scripts: esm_screen.py, round2_candidates.csv, round2_candidates_esm.csv.
- ESM-2t33-650M-UR50D, GPU (NVIDIA), 779 single-point screens + 84 combo screens + 7 round-2 sequences.
- Boltzmann CatPred submissions: 2 jobs, both accepted and confirmed terminal Success. Both CSV inputs and outputs preserved and hashed in provenance.json.
- Catalytic geometry measured from 1VA4 chain A with Bio.PDB (Python 3.12, Biopython 1.84).

## Gaps / unresolved

- No experimentally measured Km or kcat for PFE or for any candidate; all values are CatPred predictions.
- No Netsolp solubility score for the parent or selected candidates; disclosed missing.
- No structure-predicted candidate folds; fold retention is descriptive only.
- No MolProbity or Catalytic Geometry tool run was executed (budget not required by frozen protocol beyond descriptive baseline); disclosed.
