srcdir = '/home/boltzmann10/agent_scientist_boltpro_tols_scitenist_modify/science-environments/environments/antibody_design/src/task_013_c5_igdesign_cdr_redesign'

# workflow.md status update
wf = """# Workflow: task_013_c5_igdesign_cdr_redesign

## Selected portfolio
- wf_igdesign_recon: AAR computation from the released CSV (executed).
- wf_scRMSD_ref: scRMSD reference transcription from the released CSV (executed).
- wf_design: AntiBMPNN HCDR3-only + HCDR123 design, 100 sequences each (executed).
- wf_scrmsd_new: Boltz2 Fv structure prediction (7 jobs) + framework-superposed scRMSD (executed).

## Stage order
1. Verify inputs: CSV hash, native CDRs, 5I5K VH/VL sequences, CDR PDB positions. (done)
2. Compute AAR from released CSV. (done)
3. Transcribe scRMSD reference values. (done)
4. Upload complex PDB to Boltzmann. (done; partial validation approved by user)
5. Submit AntiBMPNN HCDR3-only (positions 97-111) and HCDR123 (26-33, 51-58, 97-111). (done: docs 6af6b1203faf01920dce5b21, 6af6b13e3faf01920dce5b2c)
6. Evaluate candidates: AAR vs native CDRs (done); Boltz2 structure prediction + framework-superposed scRMSD (done; reference self-check 0.000 A).
7. Deduplicate, rank, shortlist. (done: 6 candidates + reference control)

## Selection criteria (frozen)
- Hard: edits confined to the declared mask; VL and all protected VH residues identical to reference. (verified 200/200)
- Rank: AAR (recovery), then scRMSD (lower better), then sequence diversity.

## Status
All stages executed. Binding validation (KD/binder) out of scope for in-silico run.
"""
open(f'{srcdir}/workflow.md','w').write(wf)

# runs.csv
runs = """run_id,workflow_id,attempt,scope,status,inputs,outputs,notes
run_013_c5_igdesign,wf_igdesign_recon,1,HCDR3-only+HCDR123,finished,Eculizumab-C5.csv (SHA-verified),evidence/raw/aar_computed.json,AAR computed from released Inverse-Folding samples
run_013_c5_igdesign,wf_scRMSD_ref,1,positive-control,finished,Eculizumab-C5.csv,benchmark_comparison.csv,scRMSD reference values transcribed
run_013_c5_igdesign,wf_design,1,HCDR3-only,finished,5I5K complex PDB; AntiBMPNN doc 6af6b1203faf01920dce5b21,evidence/raw/antibmpnn_hcdr3only_results.csv,100 sequences positions 97-111
run_013_c5_igdesign,wf_design,1,HCDR123,finished,5I5K complex PDB; AntiBMPNN doc 6af6b13e3faf01920dce5b2c,evidence/raw/antibmpnn_hcdr123_results.csv,100 sequences positions 26-33,51-58,97-111
run_013_c5_igdesign,wf_scrmsd_new,1,reference+6-candidates,finished,7 Boltz2 Fv jobs (registry in evidence/raw/boltz2_job_registry.json),evidence/raw/scrmsd_results.json; evidence/structures/*.pdb,framework-superposed scRMSD; reference self-check 0.000 A; one corrupted submit discarded
"""
open(f'{srcdir}/runs.csv','w').write(runs)

# execution.md
exe = """# Execution: run_013_c5_igdesign (completed 2026-11-13)

## Stages executed
1. Input verification: CSV SHA-256 verified; PDB 5I5K reference (Jore et al. 2016); VH 122 aa / VL 107 aa extracted; native CDRs match CSV; CDR positions H1 26-33, H2 51-58, H3 97-111.
2. Benchmark audit: AAR computed from released samples (HCDR3-only n=62, HCDR123 n=67); scRMSD reference transcribed.
3. Design (AntiBMPNN, Boltzmann; partial-validation upload approved by user):
   - HCDR3-only: doc 6af6b1203faf01920dce5b21 (exp 20261113-064135Z-716e99), 100 seqs, T=0.1, seed 37.
   - HCDR123: doc 6af6b13e3faf01920dce5b2c (exp 20261113-064204Z-fea32f), 100 seqs.
   - Constraints: VL preserved 200/200; VH length 200/200; edits in mask 200/200; 159 unique VH.
4. Evaluation: AAR per CDR; Boltz2 Fv predictions for reference + 6 top candidates (docs in boltz2_job_registry.json); Kabsch framework superposition; scRMSD per CDR + Fv; reference self-check 0.000 A.
5. Deliverables: designed_sequences.fasta (402), candidates.csv (200), shortlist.csv (7), metrics.json, benchmark_comparison.csv, report.md, evidence.

## Deviations
- One boltzmann_submit timed out during a platform 503 blip; receipt ledger confirmed no job registered; clean resubmit performed.
- One Boltz2 job submitted with a corrupted placeholder sequence by mistake; discarded (registry _discarded entry).

## Result links
../../../../results/task_013_c5_igdesign_cdr_redesign/report.md and package.
"""
open(f'{srcdir}/runs/run_013_c5_igdesign/execution.md','w').write(exe)
print("wrote workflow.md, runs.csv, execution.md")