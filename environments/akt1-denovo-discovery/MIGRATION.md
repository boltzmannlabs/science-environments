# Migration — original workspace → repository environment

## Source

The investigation was executed inside the Agent Scientist workspace:

```
/home/boltzmann15/.sci/profiles/shravani_therapeutics1/workspace/
└── independent_akt1_denovo_discovery_20261215/
```

That directory is the **preserved original**. Nothing in it was modified,
overwritten or deleted during migration; every file referenced here remains
exactly as produced by the run (hashes recorded in
`runs/TASK-001/RUN-001/input/manifest.json` and
`results/TASK-001/RUN-001/provenance.json`).

## Mapping

| Original workspace file | Repository location |
| --- | --- |
| `hypothesis_generation.md`, `research_strategy.md`, `dataset_manifest.md`, `data_quality_report.md`, `model_selection_and_configuration.md`, `generated_molecules.csv`, `generated_molecules.sdf`, `molecular_validity_and_novelty.csv`, `physicochemical_properties.csv`, `target_activity_predictions.csv`, `target_interaction_results.csv`, `final_candidate_ranking.csv`, `hypothesis_evaluation.md`, `execution_log.md`, `final_research_report.md` | `results/TASK-001/RUN-001/artifacts/` (sha256-named copies; originals untouched) |
| `audit/end_to_end_audit_report.md`, `audit/verification_log.md`, `audit/final_research_report.md` | `results/TASK-001/RUN-001/artifacts/` |
| `improvement/final_improvement_report.md`, `improvement/scaffold_split_validation.json`, `improvement/pic50_regression.json`, `improvement/novelty_expanded.json`, `improvement/interaction_analysis.json`, `improvement/md_feasibility_assessment.md`, `improvement/predicted_pIC50_regression.csv` | `results/TASK-001/RUN-001/artifacts/` |
| `improvement/poses/candidate_XX_rankYY.pdbqt` (20 corrected re-docked poses) | `results/TASK-001/RUN-001/artifacts/` |
| `docking/candidate_docking_results.csv`, `docking/redock.log` | `results/TASK-001/RUN-001/artifacts/` |
| `data/chembl_activities.csv`, `data/chembl_activities.json`, `data/reference_smiles.json`, `data/actives_reference_complete.json`, `data/chembl_smiles_map.json`, `intermediate/full_pool.csv` | hashed in `runs/TASK-001/RUN-001/input/manifest.json`; files stay in the original workspace |
| Scripts (`*.py`), logs, structure files (`docking/4GV1.*`, prepared `*.pdbqt`) | remain in the original workspace; paths recorded in provenance and REPORT |

## Conventions

- Artifact copies are stored with the repository-mandatory component order
  `<artifact_id>_<tool_name>_<timestamp_utc>_<run_reference>_<model_identifier>_<parameters>.<extension>`;
  each `provenance.json` entry carries the full SHA-256, byte count, original
  filename, tool, timestamp, run reference, model identifier and filename
  parameters, so the copy can be verified against the original without network
  access.
- The original run produced a defective intermediate (meeko intrinsic poses in
  `docking/candidates/candidate_*.pdbqt`) and a stale deliverable
  (`target_interaction_results.csv`, `12/20` docking claim in the original
  report). Both are preserved and explicitly flagged in provenance notes and
  the REPORT; corrected evidence lives alongside them.
- This environment documents the archived run; it does not re-execute it.
  `scripts/verify_archived_run.py` checks internal consistency only.

## Publication status

Published with the owner's approval on branch `shravani-therapeutics`
(boltzmannlabs/science-environments); see PR #263. `GITHUB_ISSUE.md` holds the
prepared issue text and the exact publication command; the issue itself has not
been filed.
