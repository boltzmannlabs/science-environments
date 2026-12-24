# REPORT: efr_enzrank_nonnative_substrate_ranking

## Status: BLOCKED — no execution (honest gap)

The task manifest (inputs/input_manifest.json) contains:
- pdb_ids: []
- fetched: [] (inputs/fetched_inputs_receipt.json)
- No enzyme panel, no substrate SMILES/molecule, no reaction definition, no train/test split.

Per the task contract and clarification policy, inventing an enzyme panel or a
non-native substrate would fabricate evidence. No Boltzmann/ToolUniverse job was
submitted and no metrics were measured.

## What was done
- Read all four brief files and the input manifest.
- Verified workspace and hashes of inputs (see provenance.json).
- Wrote RUN_PLAN.json (planning frozen, selection rules cannot be frozen without outcomes).
- Wrote observations.csv (schema only, zero rows).
- Wrote selection.csv (schema only, zero rows) and selection_seal.json (sealed=false, reason recorded).
- Wrote jobs.json (zero jobs, reason recorded) and usage.json (zero Boltzmann/ToolUniverse calls).
- Wrote REPORT.md (this file) and provenance.json (SHA-256 of inputs and outputs).

## Unresolved gaps (explicit)
1. No enzyme candidates were provided.
2. No non-native substrate (SMILES/InChI or molecule) was provided.
3. No structure/sequence or 3D catalytic-site data to rank with.
4. No split/label isolation policy output to freeze beyond the manifest's split_isolation=true.
5. No metrics can be computed.

## Required to complete
A concrete enzyme panel (e.g. UniProt accessions or PDB IDs) and the target
non-native substrate (SMILES/InChI or 3D structure), plus the split/isolation
boundary for the ranking task. Given those, the workflow would:
  Stage 1 — verify/canonicalize SMILES and enzyme inputs
  Stage 2 — encode enzymes (sequences/structures) and substrate
  Stage 3 — predict enzyme-reaction/substrate compatibility (e.g. EC-number /
           substrate-scope inference, or Boltzmann enzyme-generation/catalytic-
           geometry jobs where appropriate)
  Stage 4 — validate SMILES/stoichiometry and out-of-distribution integrity
  Stage 5 — rank candidates, seal selection.csv/selection_seal.json, write REPORT

Do NOT read benchmark/reference_data/ for reference answers; it was not accessed.
