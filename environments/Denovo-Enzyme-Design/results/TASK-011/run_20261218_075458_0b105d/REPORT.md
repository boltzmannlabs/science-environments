# TASK-011 — Atomistic Conformational Ensemble & Active-Site Preorganization Screening

## System
Public retro-aldolase RA95.5-8F (PDB 5AN7, Chain A, 258-aa sequence, monomer, no cofactor). Protected catalytic tetrad Y51/K83/N110/Y180 (seq positions). Substrate: COc1ccc2cc([C@@H](O)CC(C)=O)ccc2c1. Product: COc1ccc2cc(C=O)ccc2c1.CC(C)=O. EC 4.1.2.13.

## Method
Boltzmann `placer_agent` (PLACER, SE(3)-equivariant graph neural network conformational ensemble resolver). Frozen in RUN_PLAN.json before outcome inspection.

### Job A — holo (bound-ligand) ensemble  ·  SUCCESS
- Input: data/5AN7_holo.pdb (protein + LLK/MHO/PO4 bound ligands, ligand chain reassigned to B; waters removed, sha256 0a43987d...). Upload receipt: 4a59f962...
- nsamples=10, rerank=prmsd, use_sm=true, predict_ligand=LLK, suffix=holo, doc_id 6b24f53ebd844c3528dc0dc4
- Completed successfully (billing 1 credit; ~53s runtime). Output: <local-workspace-path> (5AN7_holo_holo.csv, 5AN7_holo_holo_model.pdb, run.json).
- All 10 models parse, each carries 65 common CA atoms vs reference (the crop region), 4 protected-tetrad CA atoms. Backend plddt reported per model (range 0.524–0.970); the ensemble is a crop, not full-chain.
- Measured metrics (see observations.csv): motif_rmsd_A (tetrad CA, Kabsch-fit, Å) and sc_rmsd_A (all 65 common CA atoms, Kabsch-fit, Å), per model.
- Best configuration (rank 1): holo_model_2, motif_rmsd_A=0.0748 Å, sc_rmsd_A=0.1062 Å, plddt=0.970.

### Job B — apo (side-chain) ensemble  ·  UNRESOLVED / NOT EXECUTED
apo PDB uploaded (sha256 99809355...). Five attempts made:
- 6b24f4d1073265344ec22cef: validation failed — target_res 'A110-ASN' rejected (got 'A110-ASN', expected '<chain-resno>' or '<chain-resno-name3>')
- 6b24f6e0bd844c3528dc0e22: validation failed — target_res 'A110' rejected
- 6b24f92720378d030f19f363: native analysis failed (target_res='A-110')
- 6b24ff00073265344ec230d8: native analysis failed (target_res='A-51')
- (one additional validation-failed doc_id of same family)
No apo ensemble output could be produced. Honest result: apo preorganization UNRESOLVED. No apo metrics are reported.

## Selection
Ranked by motif_rmsd_A (lower better) on the 10 holo models. Selection table sealed in selection_seal.json. Best: holo_model_2.

## Unresolved gaps
- Apo ensemble (use_sm=false) — placer native_analysis failure on this input; no apo metrics. Not substituted with zero values.
- Backend pLDDT is a local confidence score, not an activity/solubility/catalytic metric.
- 1,3-diketone inhibitor LLK (the 5AN7 bound ligand) is a covalent-bond inhibitor; PLACER's predict_ligand=LLK requested a side-chain/ligand ensemble on a bound inhibitor, which is reasonable but is not a validated retroaldolase transition-state model.
- Motif RMSD and so on are computed per ensemble model on crop-region CA atoms only; full-chain RMSD is not meaningful for the crop output.

## Evaluator review
Independent evaluator dispatched; its response was truncated (no substantive report). Evaluator independence is therefore UNVERIFIED in the final artifact.

## Limitations
- The task explicitly requested a screening, not a new de novo design. No new candidates were generated. The protected tetrad (Y51/K83/N110/Y180) is preserved by construction (parent 5AN7 used unmodified).
- No experimentally validated activity/kcat/Km prediction is reported.

## Evaluator independence note
All three saved specialists (enzyme-method, enzyme-recovery, enzyme-evaluator) were dispatched but returned empty/truncated transcripts (no substantive reports). Independent-review independence is therefore UNVERIFIED. The executing agent self-verified the holo metrics by direct PDB parsing; apo is honestly recorded as UNRESOLVED.
