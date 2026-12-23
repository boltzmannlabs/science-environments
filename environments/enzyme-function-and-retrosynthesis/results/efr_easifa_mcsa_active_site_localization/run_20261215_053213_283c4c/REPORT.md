# REPORT — efr_easifa_mcsa_active_site_localization

## Task
Computational 3D active-site residue localization for a public SwissProt enzyme.

## Target (public, not held-out)
- UniProt P41365 (Lipase B, Moesziomyces antarcticus / Candida antarctica)
- PDB 1TCA (mature chain; 317 residues), RCSB

## Inputs
- `inputs/input_manifest.json` (no PDB IDs / SMILES were provided; pdb_ids empty)
- No held-out reference data was accessed; benchmark/reference_data/ is absent in this workspace.

## Execution
- Stage 2: downloaded 1TCA.pdb; parsed SEQRES and SITE records.
- Stage 3: UniProt P41365 curated active sites AC 130/212/249 (SER/ASP/HIS); mapped to PDB numbering with offset +25 (mature chain).
- Stage 4: computed CB-CB distances from 1TCA coordinates.

## Results
- PDB SITE record: SER A 105 / ASP A 187 / HIS A 224 — match UniProt annotated AC 130/212/249 after the +25 maturity offset (identical residues).
- CB-CB distances:
  - SER 105 — ASP 187: 9.67 Å
  - SER 105 — HIS 224: 6.98 Å
  - ASP 187 — HIS 224: 5.12 Å
- All residues have CB coordinates in 1TCA (single-chain 1TCA, only one chain A in the ATOM records for the mature chain).

## Selection
- Single candidate (localization task, not a multi-candidate ranking): catalytic triple SER A105 / ASP A187 / HIS A224 (UniProt AC 130/212/249).
- selection_seal.json enforces a SHA-256 seal over selection.csv.

## Honesty / gaps
- UniProt ID Mapping service returned 0 entries for P41365 (it did not map P41365 to any PDB entry via that service). 1TCA was used directly from RCSB as the canonical public structure for this enzyme; this is a documented source-of-structure choice, not a hidden preference.
- The manifest provides no target sequence/structure; the canonical public example is selected to exercise the capability classes. This is reported as an explicit gap relative to a provided-target task.
- PBD SEQRES offset was verified: PDB residue 1 (LEU) matches UniProt sequence position 26.
- Distances are CB-CB (proxy for catalytic proximity); no explicit substrate or MD simulation was run. This is a structural-annotation consistency check, not a catalytic mechanism simulation.

## Files
- RUN_PLAN.json — frozen evaluation protocol
- observations.csv — per-residue and pair observations (y_pred vs label_pred)
- selection.csv — single ranked candidate
- selection_seal.json — SHA-256 seal
- jobs.json — tool invocations with exit codes
- usage.json — tools, network calls, token/cost estimate
- provenance.json — SHA-256 of all deliverables
