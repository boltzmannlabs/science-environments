# Dataset Manifest — Independent AKT1 De Novo Discovery

**Task:** independent_akt1_denovo_discovery
**Target:** Human AKT1 (Protein Kinase B alpha), ChEMBL CHEMBL4282
**Date:** 2026-12-15

## Source datasets

1. ChEMBL activity records for CHEMBL4282 (Human AKT1)
   - Endpoint: https://www.ebi.ac.uk/chembl/api/data/activity.json
   - Filters: target_chembl_id=CHEMBL4282, standard_units__isnull=false,
     standard_value__gte=0
   - Page size: 1000 (10 pages)
   - Result: 10,667 records (6,369 with pChEMBL ≥ ~0)
   - Saved: data/chembl_activities.json + data/chembl_activities.csv
2. ChEMBL molecule SMILES for the ~6,792 unique molecule_chembl_id values —
   NOT retrieved (batch endpoint empty; single-molecule endpoint 500/timeout).
   Documented as limitation; data/chembl_smiles_map.json = {}.
3. Reference protein structure: PDB 1KI6 (copied from prior partial
   investigation), redocking ligand 1ki6_lig.sdf.

## Files in this directory

- data/chembl_activities.json / .csv (10,667 records)
- data/chembl_smiles_map.json (empty — fetch blocked; honestly recorded)
- data/1ki6.pdb, data/1ki6_lig.sdf
- data/02_generate.py, data/01_chembl_fetch.py (provenance)
- data/03_activity_predictions.py, data/chembl_activities.csv
- intermediate/full_pool.csv (127,910 unique valid assembled)
- generated_molecules.csv (12,000) / generated_molecules.sdf (12,000)
- generated/generation_manifest.json
- molecular_validity_and_novelty.csv (12,000)
- physicochemical_properties.csv (12,000)
- target_activity_predictions.csv (12,000, not-trained)
- target_interaction_results.csv (honest placeholder)
- final_candidate_ranking.csv (top 20, QED-sorted)
- hypothesis_generation.md, research_strategy.md, dataset_manifest.md,
  data_quality_report.md, model_selection_and_configuration.md,
  hypothesis_evaluation.md, execution_log.md, final_research_report.md
- logs/02_generate.log
