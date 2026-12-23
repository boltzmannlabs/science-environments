# REPORT - task_043_metric_solubility_netsolp_camsol_retained (agent-alone)

Run ID: run_20261214_110636_c457c1
Started: 2026-12-14T11:06Z
Status: BLOCKED - missing parent input (honest stop)

## What was done
- Read brief/TASK.md, brief/ENVIRONMENT_SPEC.md, brief/MODELS_AND_TOOLS.md and inputs/input_manifest.json.
- Scanned the current Boltzmann tool-contracts.v1.json catalogue (read-only) to identify the relevant capabilities.
- Froze the frozen-protocol state in RUN_PLAN.json (with the explicit missing-parent gap).
- Wrote empty-but-correct selection.csv and a null selection_seal.json (no selection exists).
- Wrote observations.csv with the parent marked MISSING (no fake value).
- Wrote jobs.json (zero scientific submissions, zero jobs), usage.json (zero scientific resources consumed).
- Computed SHA-256 hashes for all frozen input files and wrote them in provenance.json.

## What is missing (blocking)
1. No parent sequence, no PDB ID, no substrate SMILES, no reaction definition in inputs/input_manifest.json (pdb_ids is empty, fetch_required=false, fetched_inputs_receipt.json lists zero fetched items).
2. The task title references "CAMSol"; CAMSol appears nowhere in the current Boltzmann catalog (verified by scanning tool-contracts.v1.json for "camsol"). Solubility screening is executable via Netsolp (NetsolP) or plm_sol_agent (PLM_Sol).
3. Without a parent sequence/structure there is nothing to generate, screen, or compare. I did NOT substitute a sequence from another task or invent a parent.

## Tool catalogue findings (read-only)
- Boltzmann (active): Netsolp (NetsolP solubility), plm_sol_agent (PLM_Sol E. coli solubility), catpred_agent (CatPred kcat/Km/Ki with uncertainty), kcat_agent (kcat/Km), enz_prop_agent (TemBERTure Tm, EpHod pHPred, enzyme_solubility, function/substrate prediction), ligand_mpnn_agent (LigandMPNN incl. soluble_mpnn), hyinv_agent, cfpgen_agent, rfd3_agent, rfd4_enzymes_agent, Protein_Structure_Prediction_agent (AlphaFold Monomer ColabFold).
- CAMSol: no matching contract (verified absent). No tool was invoked.
- The Netsolp contract requires an uploaded CSV with an exact "Sequences" column; the PLM_Sol contract requires FASTA/CSV or inline sequences.
- The kcat/catpred contracts require a substrate SMILES - absent here.

## Constraints honored
- No held-out reference files accessed.
- No candidate sequences fabricated. No metrics invented. MISSING is reported, never zero.
- Split isolation: only public inputs used (none).

## What is needed to finish
- A parent sequence (or PDB ID for fetching a public structure) and a substrate SMILES / reaction definition for the pKa/kcat retention check.

## Usage
- Scientific submissions: 0. No Boltzmann jobs queued. No GPU/compute consumed.

## Acknowledgement
The task cannot be completed to a scientifically valid selection without a parent input. All deliverable files are written, with the missing endpoint marked explicitly. Deliverables are NOT silently filled in with placeholders.
