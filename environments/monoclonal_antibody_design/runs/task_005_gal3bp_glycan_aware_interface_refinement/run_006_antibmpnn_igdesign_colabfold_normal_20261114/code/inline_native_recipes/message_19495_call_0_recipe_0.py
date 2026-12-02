import json, hashlib, re
base="/home/boltzmann10/new_agent_scienece_env/science-environments/environments/antibody_design"
src=f"{base}/src/task_005_gal3bp_glycan_aware_interface_refinement/gal3bp_results"
# per-W stage notes in logs/ (W1-W4): small pointers so dirs aren't empty and each stage carries its own record
notes={
 "gal3bp_w1_ref_complex/logs/stage_log.md": "# W1 reference complex\nInputs: 7kew.pdb (PDB 7KEW), AF-Q08380.pdb, Q08380.{fasta,xml}, anarci_out, ref_rank1_clean.pdb.\nTools: Boltz2 doc 6af844cd9de6b44b075d7a93 (pairs, aux) -> Multimer_Structure_Prediction doc 6af879cf9de6b44b075d7f4c (5-model ternary ref).\nOutputs: outputs/ (interface_map_ref_rank1.json, interface_chem_ref.json, glycan_dsasa_ref_E1approx.json, prodigy_ref.txt), outputs_afm/ (native zip).\nHeadline: iptm 0.26-0.32; 26 residue pairs; 9 H-bonds; Prodigy -9.2; glycan dSASA 245.3 A2 (N344, C276-350 window, simplified model).",
 "gal3bp_w2_cdr_design/logs/stage_log.md": "# W2 CDR design\nInput: ref_rank1_clean.pdb (AFM rank_001 ternary).\nTool: AntiBMPNN doc 6af89b4ed29658acc304eef4 (chains A,B designed; masks A:27-38,56-65,105-119 / B:27-38,55-61,105-106; antigen C fixed; 20 generations). First attempt 6af8999b9030bff4164485c2 validation_failed (mask position 113 > VL length 106; masks rebuilt from non-gap ANARCI indices).\nOutputs: outputs/candidate_designs.json (19 unique of 20; scores 0.336-0.400) + native zip.",
 "gal3bp_w3_candidate_eval/logs/stage_log.md": "# W3 matched candidate evaluation\nInputs: payload_G3BPD-{14,04,17}.txt (programmatic, sha256-verified 122/106/567 segments), candidates_all.fasta.\nTools: Multimer_Structure_Prediction docs 6af89d409850a93adf67dbf3 (G3BPD-14), 6af89d539030bff41644864d (G3BPD-04), 6af8a897445ae94313c3cfa6 (G3BPD-17); interface_chemistry.py; Prodigy; glycan_dsasa.py; candidate_persistence.py; ANARCI.\nVerification: every downloaded model's VH/VL byte-verified vs candidate_designs.json.\nHeadline: iptm 0.68/0.66/0.56 vs ref 0.32; glycan dSASA 222.2/217.2/217.5 A2 (0 clashes); 0 rank-1 pairs persist >=3/5 models; Prodigy -8.7/-8.7/-8.6. Voided submissions listed in outputs/w3_job_registry.json.",
 "gal3bp_w4_interface_sampling/logs/stage_log.md": "# W4 interface sampling\nInput: ref_rank1_clean.pdb + the 5 AFM reference models (outputs_afm zip).\nTools: w4_interface_sampling.py (local); Protenix base 3 seeds x 5 samples with real MSAs (GPU RTX 3090, 4m19s).\nHeadline: 0/130 reference contact pairs persist >=3/5 models (RMSD 18-28 A); Protenix iptm 0.146-0.166 with no pair shared by >1 sample — three independent engines agree the borrowed-scaffold interface is not reproducible at predictor level.",
}
for rel,txt in notes.items():
    open(f"{src}/{rel}","w").write(txt)
print("stage logs written:", len(notes))
# verify no empty W dirs remain
import os
empty=[d for d in ("gal3bp_w1_ref_complex/logs","gal3bp_w2_cdr_design/inputs","gal3bp_w2_cdr_design/logs","gal3bp_w3_candidate_eval/logs","gal3bp_w4_interface_sampling/inputs","gal3bp_w4_interface_sampling/logs") if not os.listdir(f"{src}/{d}")]
print("empty dirs now:", empty or "none")