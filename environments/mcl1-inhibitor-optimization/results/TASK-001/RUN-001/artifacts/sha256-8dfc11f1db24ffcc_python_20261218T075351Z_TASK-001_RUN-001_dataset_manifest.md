# Dataset Manifest — De Novo Lead Optimization for MCL1 Inhibitors

## Sources

- Reference MCL1 inhibitor SMILES/potency: literature curation via web_search (S63845, MIK665/S64315, A-1210477, MIM1).
- MCL1 sequence: UniProt Q07820 (human Mcl-1), 270 aa (extracted from the FASTA, length 350 in CSV because whitespace/empty lines were preserved).
- Boltzmann global_ic50 predictions: 50 top QED/similarity candidates, job ID 6b2240eae8c6aac9f117a78f.

## Files

| File | Contents |
|---|---|
| data/reference_molecules.csv | 4 literature references (R1 S63845, R2 MIK665, R3 A-1210477, R4 MIM1) |
| data/reference_molecules_truncated.csv | Truncated references for drug-likeness (R1, R2) + R4 MIM1 |
| data/variants_with_props.csv | 6437 variants with descriptor properties + Tanimoto similarity |
| data/final_candidates.csv | 314 single-fragment candidates (property pass + QED >= 0.5 + sim >= 0.4) |
| data/final_candidates_with_ids.csv | Plus stable IDs MLC-0001..314 |
| data/boltzmann_ic50_input.csv | 50 top-50 input for Boltzmann |
| data/final_candidates_with_affinity.csv | 314-candidate table with pIC50/IC50_nM for the 50 predicted |
| data/final_candidate_ranking.csv | 50 Boltzmann-predicted candidates ranked by pIC50 |
| data/optimized_molecules.csv / .sdf | Same 314 candidates, with IDs and Boltzmann results joined |
| data/physicochemical_properties.csv, molecular_validity_and_novelty.csv, binding_affinity_predictions.csv, structural_similarity_analysis.csv | Per-candidate descriptor/similarity view |
| data/parent_vs_optimized_comparison.csv | delta pIC50 vs reference |
