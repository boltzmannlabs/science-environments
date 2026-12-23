# TASK-008 — Atom-Level Theozyme Scaffolding on the AME Benchmark

## Status: BLOCKED / PARTIAL — no candidate metrics produced

## Objective
Run atom-level theozyme scaffolding on the AME benchmark (41 M-CSA catalytic sites, EC 1–5).

## What was done
- Read brief/TASK.md, brief/ENVIRONMENT_SPEC.md, brief/MODELS_AND_TOOLS.md, inputs/input_manifest.json.
- Verified input isolation: benchmark/reference_data/ is strictly isolated; inputs/ contains only the manifest and an empty fetched_inputs receipt (fetched: [], pdb_ids: [], fetch_required: false).
- Froze RUN_PLAN.json (objective, metrics, selection rule, data isolation) before any outcomes were inspected.
- Discovered callable Boltzmann tools relevant to the task: Enzyme_RFD3 (motif-conditioned scaffolding), Genzyme_Generation, Catalytic_Geometry, Mol_Probity.

## What was NOT done and why
No candidate was generated, scored, or selected. Every scaffold-generating capability (Enzyme_RFD3, Genzyme_Generation) requires either an uploaded motif-bearing structure with named motif residues (RFD3) or explicit substrate/product SMILES (Genzyme). Neither was provided in this workspace, and the 41 AME reference sites reside in the isolated benchmark/reference_data/ directory, which the task rules forbid reading. Fabricating a motif structure or sequence would violate the never-fabricate rule, so no remote job was submitted and no metrics are reported.

## Unresolved gaps
- Missing AME motif/structure inputs: no motif coordinates, no catalytic-group atom mapping, no ligand/TS coordinates, no sequence/length, no EC context. Consequently, the 41-site benchmark cannot be executed.
- Missing pLDDT: no folding/assessment capability was invoked (would require an actual candidate structure, which requires the missing inputs).
- split isolation: no train/test split metadata provided; the split_isolation protected constraint was recorded but could not be enforced against reality.

## Deliverables
RUN_PLAN.json, observations.csv (empty schema), selection.csv (empty), selection_seal.json (unsealed), jobs.json (no remote jobs; discovery records), usage.json, REPORT.md, provenance.json.

## What is needed to complete
Provide, for each M-CSA site (or a labeled sub-set): unindexed atom-level functional-group coordinates (motif), ligand/TS coordinates, EC/context metadata, and the train/unlabeled split assignment. With those, Enzyme_RFD3 (motif scaffolding) + Catalytic_Geometry (geometry validation) + Mol_Probity (quality gates) can be dispatched under the same frozen plan, and candidate metrics/selection can be produced.

## Metrics
None reported. Empty observations/selection files, not zeros.
