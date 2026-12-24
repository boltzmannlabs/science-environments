# REPORT — task_041_csr_salad_nad_p_h_cofactor_specificity_rev

Environment: `enzyme-variant-optimization` · Approach: `agent-alone` · Profile: `enzyme-wave1-alone`
Run: `run_20261214_130245_6b6f14` · Reported: 2026-12-14T13:07:01Z (UTC)

## Outcome: INCOMPLETE — blocked; no parent construct exists in the inputs

The task asks for NAD(P)H cofactor specificity reversal in a Rossmann-fold oxidoreductase (ketoreductase / alcohol dehydrogenase / xylose reductase family). The workflow cannot be executed because the frozen inputs contain no parent:

- `inputs/input_manifest.json`: `pdb_ids: []`, `fetch_required: false`; no sequence, no SMILES, no protected residues, no edit regions, no split definition.
- `inputs/fetched_inputs_receipt.json`: `fetched: []` — nothing was supplied or fetched.
- Workspace inspection: no FASTA, PDB/mmCIF, SDF, or reaction files anywhere in the run directory.

ENVIRONMENT_SPEC.md is explicit that "an accession alone is not a verified construct", and the enzyme-variant-optimization skill defines the blocked path for exactly this manifest signature. Inventing a parent enzyme, substrate, or candidate is prohibited, so no scientific computation was performed. This report is the honest deliverable for the blocked state.

## What was actually done (all read-only or local bookkeeping)

1. Read all brief files, the manifest, the fetch receipt, START_SCI_TASK.txt and launch_settings.json; verified `brief_sha256` in launch_settings.json matches the computed hash of brief/TASK.md (integrity check passed).
2. Inspected the Boltzmann canonical catalogue (`tool-contracts.v1.json`, 137 tools): identified the executable capability chain that a future unblocked run would use — generation (`rfd3_agent` Enzyme RFD3, `ligand_mpnn_agent` LigandMPNN, `cfpgen_agent`, `hyinv_agent`, `rfd4_enzymes_agent`, `Genzyme_Generation`, `actseek_agent`), screening (`catpred_agent`, `kcat_agent`, `enz_prop_agent`, `plm_sol_agent`, `Netsolp`, `Thermal_MPNN_agent`, `stability-binding-ddg_agent`), structures (`Boltz2`, AlphaFold monomer/multimer, `protenix_v1_agent`), quality/catalysis (`mol_probity_agent`, `Catalytic_Geometry`, `plip_agent`, `usalign_agent`, `placer_agent`). Recorded in jobs.json with status `not_submitted`.
3. Queried the ToolUniverse deferred catalogue (72 tools): all are biological-database lookups; none matches the required generation/structure/catalytic-assessment capability classes.
4. Probed the local Python environment: biopython 1.88, numpy 2.5.5, pandas 3.1.2, scipy 1.18.1 available; rdkit, torch, esm/fair-esm, boltz, openfold absent. Nothing locally executable for the required stages.
5. Asked the operator once via `clarify` whether a parent construct would be supplied. The question timed out (120 s, no response); the YOLO policy applied the contract-supported default "Write honest INCOMPLETE deliverables". This is disclosed as a policy decision, not a user answer.
6. Wrote the deliverable set with SHA-256 hashes (provenance.json) and sealed the empty selection (selection_seal.json).

Explicitly NOT done: no literature or web search for the "Salad" system (held-out-winner exposure risk; an accession would not be a verified construct; manifest says fetch_required=false), no Boltzmann/ToolUniverse submissions (zero jobs, zero charges), no candidate generation, no screening, no structure prediction, no benchmark/reference_data access.

## Findings

None. No measurement exists: the primary endpoint (cofactor specificity, e.g., (kcat/Km)_NADPH/(kcat/Km)_NADH or a cofactor-binding ΔΔG between NAD and NADP states) is recorded as UNRESOLVED_PENDING_PARENT, with a blank value — never zero. The catalogue contains no dedicated NAD(P) cofactor-specificity predictor; the nearest executable chain is cofactor-aware generation plus binding/property screening, all of which require the parent.

## Deliverables in this workspace

| File | Content |
| --- | --- |
| RUN_PLAN.json | Frozen record: inputs+hashes, parent=null, gap list, budget ceilings, planned per-stage methods (not submitted), unresolved metric, deviations (none) |
| observations.csv | Single PARENT row, primary_endpoint=UNRESOLVED_PENDING_PARENT, value blank, status NOT_MEASURED |
| selection.csv | Header-only: `candidate_id,rank,sequence,sequence_sha256` (union of manifest and spec column sets; see decisions.md D4) |
| selection_seal.json | SHA-256 of the actual header-only selection.csv; status `empty_no_eligible_selection` |
| jobs.json | 0 submissions; capability inspection per stage with `not_submitted` status; unresolved requests |
| usage.json | All usage fields null (nothing consumed or measurable); n_scientific_submissions=0 verified |
| REPORT.md | This report |
| provenance.json | SHA-256 of every input and every output artifact |
| decisions.md | Decision log D1–D8 including the disclosed YOLO policy default |

candidates.fasta, candidate_history.csv and structure_evidence/ are intentionally absent (no candidates were generated; empty stubs would imply content that does not exist).

## Unresolved gaps and exact unblocking requests

To execute this task for real, supply (any subset unblocks the corresponding stage):

1. Parent construct: exact amino-acid sequence (FASTA), source organism, and construct boundaries (tags/truncations/known mutations).
2. Parent structure: PDB ID or coordinate file with the bound cofactor state (NADP(H) vs NAD(H)) and chain/component mapping.
3. Chemical identities: substrate and cofactor SMILES with correct oxidation/protonation states (NADP+/NADPH, NAD+/NADH), plus the reaction definition.
4. Design constraints: protected catalytic/cofactor-binding residues, allowed edit regions, and the train/test split boundaries (manifest requires split isolation).

With those, the frozen budgets (≤24 unique sequences incl. parent, ≤8 substitutions/variant, ≤2 revision rounds, ≤60 submissions, ≤5 final candidates) and the planned tool chain in RUN_PLAN.json apply without change.

## Compliance statement

No metric, sequence, structure, or job ID was fabricated. No held-out reference table, winning mutation, or benchmark answer was accessed (benchmark/reference_data/ was never opened). Unknown quantities are reported as missing/null/blank, never as zero. The single deviation from a normal run — the blocked path — follows the environment's own contract and is logged in decisions.md.
