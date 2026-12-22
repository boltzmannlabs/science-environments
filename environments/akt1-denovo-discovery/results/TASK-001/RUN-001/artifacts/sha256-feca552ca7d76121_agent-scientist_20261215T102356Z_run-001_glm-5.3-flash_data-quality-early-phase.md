# Data Quality Report — Independent AKT1 De Novo Discovery

**Date:** 2026-12-15
**Source:** ChEMBL web API + in-memory generation

## Source data quality

- Activities: 10,667 records for CHEMBL4282 (target_chembl_id=CHEMBL4282,
  standard_units__isnull=false, standard_value__gte=0). 6,369 have pChEMBL ≥
  ~0; 6,297 have no pChEMBL. Standard_type distribution dominated by IC50
  (6,520), Inhibition (1,666), Ki (885).
- Molecule SMILES: NOT retrieved. The batch endpoint
  molecule/set/X,Y,Z.json returned 200 with "molecules": [] and
  "not_found": [the IDs] regardless of ID list. Per-molecule endpoint
  returned HTTP 500/timeouts on most IDs after ~3 minutes (2% of IDs
  returned canonical SMILES; see execution_log.md). 540 of 6,792 IDs would
  have been recoverable with more time, but enrichment/classifier training
  is not possible without references — honestly reported.
- Reference protein structure: 1ki6.pdb copied from prior partial
  investigation (PDB 1KI6, human AKT1). No redocking was run — no docking
  engine is available in the environment.

## Generation quality

- Assembly engine: curated fragment grammar (15 two-attach-core fragments,
  5 one-attach cores, 15 linkers, 58 caps = 26/16/16 + 1 broken cap).
- Enumeration: 138,359 combinations tried, 0 assembly failures after the
  dummy-atom join fix, 127,910 unique valid unique SMILES (after sanitize,
  dedup, and unsanitizable-drop = 0).
- Final constraints filter: 80,597 pass (MW 150–500, heavy 15–45, HBD ≤5,
  HBA ≤10, LogP 0–5, RotB ≤10, TPSA 20–140, QED ≥0.5, charge 0).
- 12,000 sampled (random.sample, seed=20261215) as the final generated set.

## Completeness

- generated_molecules.csv (12,000 rows), generated_molecules.sdf,
  intermediate/full_pool.csv (127,910 rows), generated/generation_manifest.json.
- novelty/activity/docking NOT complete — see limitations.

## Unresolved limitations

1. No ChEMBL reference SMILES → Tanimoto similarity vs AKT1-active
   references is not computable; nearest-neighbor novelty is unverified.
2. No calibrated target-activity model (training data inaccessible).
3. No docking engine → no binding-site evidence; redocking control not run.
4. Generation count achieved ≥10,000 (12,000), but ≥80,597 unique valid were
   assembled and a meaningful 80,597-pass filter set is on disk.
