# TASK-016 De Novo Zinc Metallohydrolase Design — Run Report

**Run ID:** run_20261214_131642_33be91  
**Environment:** Denovo-Enzyme-Design  
**Task:** TASK-016 — End-to-End De Novo Zinc Metallohydrolase Design  
**Status:** BLOCKED — essential input missing (reactant/product SMILES)  
**Created (UTC):** 2026-12-14T13:30:00Z  
**Executed as:** agent-alone (no specialist subagents)

## Executive Summary

The task brief describes a Tetrahedral Zn(II)-(His)3-OH2 metalloesterase / metallohydrolase DFT theozyme for 4-MU ester/amide hydrolysis. The input manifest provides the reaction family name but **no reactant/product SMILES and no stereochemistry**. The user was asked for these via structured clarification and selected "4-MU ester hydrolysis SMILES (you will paste next)", but no SMILES arrived before the turn ended.

Because essential chemical inputs are missing, **no candidate was generated**, **no Boltzmann job was dispatched**, and **no metrics exist**. The deliverable files are honest partials; selection is unsealed.

## Inputs and Hashes

| File | SHA-256 |
| --- | --- |
| brief/TASK.md | 0b74438c1ad63e5aa9f1614d1d5c9a31880bd9731f69513ba0544b48445fb397 |
| brief/ENVIRONMENT_SPEC.md | aee0e232c1f2049b2204cbd7d0187ae5ded1fefddd8711bdf57b827ade8143be |
| brief/MODELS_AND_TOOLS.md | 23f02e333ea4704ec58a021b2f454bd77f782c5f4e63e17d3e5a8d6a5139a849 |
| inputs/input_manifest.json | 5e1cacd84c16b1fda14f6a92268492c069a8b42231daf7d03d9b933a669db28b |
| inputs/fetched_inputs_receipt.json | aae5e22c6bdd28bf4125a8651d0a739b018ec36f9f0a3631e79a364fd032457e |
| launch_settings.json | 7cfb84e433fe8466bfb1b11c22659aab39233568da288f8c2a0152c8cba48412 |
| START_SCI_TASK.txt | 26303cf6a7e4156d4ee49b2ab4f72b47a2f82e45e8e5f62c172eae4cf6d5649f |

## Resolved vs Unresolved

**Resolved:** reaction family (4-MU ester/amide hydrolysis), theozyme geometry (Zn(II)-(His)3-OH2 tetrahedral), assembly preference unspecified (monomer assumed pending confirmation), task ID/environment ID/run ID.

**Unresolved:** reactant/product SMILES and stereochemistry; shortlist size K; explicit sequence bounds; fixed catalytic identities; any reference structure/PDB ID (none supplied).

**Held-out isolation:** benchmark/reference_data/ was NOT accessed.

## Tool Selection Plan (not executed)

- Boltzmann Genzyme_Generation / Enzyme_RFD3 (rfd3_agent) for de novo scaffold generation conditioned on motif+SMILES — requires SMILES and confirmed assembly.
- Boltzmann Protein_Structure_Prediction_agent / ColabFold for independent fold assessment.
- Boltzmann Catalytic_Geometry for reaction-specific geometry checks.
- Boltzmann Netsolp / EasIFA-2 / PLM_Sol for solubility endpoints.
- Boltzmann Mol_Probity for structure-quality gates.
- All planned under agent_selected policy; no local model installs; no fabricated metrics.

## Deliverables

- RUN_PLAN.json — frozen request-only plan; stages frozen but no candidate semantics
- observations.csv — header only (candidate_id, motif_rmsd_A, sc_rmsd_A, plddt); zero rows
- selection.csv — header only (candidate_id, rank, sequence); zero rows
- selection_seal.json — sealed:false; schema frozen only
- jobs.json — 0 jobs dispatched; no Boltzmann uploads or submissions
- usage.json — 0 remote jobs; 0 remote cost; 1 local hash script
- provenance.json — input hashes, toolchain, blocked status
- REPORT.md — this file

## Selection Status

selection_seal.json has sealed=false. No candidates considered. No selection rules frozen against real candidate outcomes. The frozen selection schema is documented but the selection itself cannot proceed.

## Stop Reason

BLOCKED — missing essential input. No qualified candidates. 0 requested, 0 generated, 0 evaluated, 0 qualified.

## What is needed to finish

1. Reactant and product SMILES (and stereochemistry) for the 4-MU ester/amide hydrolysis reaction.
2. Assembly preference (monomer assumed pending confirmation).
3. Shortlist size K (or explicit service default).
4. (Optional) reference structure/PDB ID and fixed catalytic motif coordinates.

Once supplied, the plan is already frozen; only step 2 (normalize reaction) and onward can start. No existing candidate evidence should be reused.

## Scientific Limitations

No in silico prediction, fold, solubility, aggregation, catalytic geometry, or activity has been computed. The theozyme geometry is described in the brief only; no geometry has been modeled. Any future result must be computed via the authorized Boltzmann connector and recorded in jobs.json.
