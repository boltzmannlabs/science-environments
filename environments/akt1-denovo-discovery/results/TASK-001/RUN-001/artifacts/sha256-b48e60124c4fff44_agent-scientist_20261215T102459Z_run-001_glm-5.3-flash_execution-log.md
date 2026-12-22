# Execution Log — Independent AKT1 De Novo Discovery

**Date:** 2026-12-15

## Timestamps (UTC)

- 10:00 — Directory created; hypothesis_generation.md, research_strategy.md written.
- 10:00–10:05 — Fetched 10,667 ChEMBL activities (10 pages, 1000 each). Saved
  to data/chembl_activities.json / .csv.
- 10:05–10:26 — Molecule SMILES fetch via per-molecule endpoint with ThreadPoolExecutor
  (8 workers). Returned 0 canonical SMILES after ~20 min; API returned 500 /
  read timeouts on most IDs; batch endpoint returns 200 with empty molecules
  lists regardless of ID list. data/chembl_smiles_map.json = {}.
- 10:00 — Copied 1ki6.pdb and 1ki6_lig.sdf from prior partial investigation
  (provenance: prior AKT1denovo discovery run).
- 10:18–10:33 — Generation step: legacy generator initially produced 89
  final molecules (bug: dummy handling in join()). Fixed join() bug;
  re-ran: 138,359 combinations, 0 assembly failures, 127,910 unique valid,
  80,597 pass constraints, 12,000 sampled (seed=20261215). Final set in
  generated_molecules.csv / generated_molecules.sdf. Manifest at
  generated/generation_manifest.json.
- 10:40 — Validation CSVs written: molecular_validity_and_novelty.csv,
  physicochemical_properties.csv (12,000 rows each).
- 10:42 — target_activity_predictions.csv written with NaN probabilities and
  not-trained status. No reference SMILES available.
- 10:42 — final_candidate_ranking.csv written (top 20 by QED, with
  honest caveats).
- 10:42 — target_interaction_results.csv written as honest placeholder
  (docking not executed).
- 10:45 — hypothesis_evaluation.md, data_quality_report.md,
  model_selection_and_configuration.md, dataset_manifest.md, this log.

## Failure records

- ChEMBL single-molecule endpoint: HTTP 500 / read timeouts on most IDs
  (>95% of 6,792 IDs). Honestly reported; not faked.
- Batch endpoint molecule/set/: returned 200 with empty molecules list
  regardless of ID list (documented in execution).
- Legacy generator had a dummy-molecule join bug (silently dropped two-attach
  core chains); fixed in step 2.

## Provenance

- No experimental data was fabricated.
- No predictions are presented as experimental results.
- No overwriting of previous investigations.
