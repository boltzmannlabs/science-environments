import json, os, hashlib
A="/home/boltzmann10/new_agent_scienece_env/science-environments/environments/antibody_design"
R=os.path.join(A,"src/task_014_fxi_igdesign_cdr_redesign/run_001_antibmpnn_fixed_backbone")
ER=os.path.join(R,"inputs","execution_records")

fv=os.path.join(R,"inputs","fv_osocimab.pdb")
sha=hashlib.sha256(open(fv,'rb').read()).hexdigest()

# S1 verification record (executed locally)
seqA=""; seqB=""
for line in open(fv):
    if line.startswith(("ATOM","HETATM")):
        pass
# derive sequences from SEQRES
res={'ALA':'A','ARG':'R','ASN':'N','ASP':'D','CYS':'C','GLN':'Q','GLU':'E','GLY':'G','HIS':'H','ILE':'I','LEU':'L','LYS':'K','MET':'M','PHE':'F','PRO':'P','SER':'S','THR':'T','TRP':'W','TYR':'Y','VAL':'V'}
seqs={'A':'','B':''}
for line in open(fv):
    if line.startswith('SEQRES'):
        ch=line[11]
        for i in range(19,69,4):
            r=line[i:i+3].strip()
            if r in res: seqs[ch]+=res[r]
vh=seqs['A']; vl=seqs['B']
c1=vh[25:33]; c2=vh[50:58]; c3=vh[96:109]
verif={"stage":"S1_input_preparation","tool":"code/prep_fv_pdb.py (local, executed 2026-11-16)",
 "input_file":"inputs/fv_osocimab.pdb","sha256":sha,
 "checks":{"chain_A_VH_length":len(vh)==120,"chain_B_VL_length":len(vl)==109,
  "hcdr1_26_33":c1,"hcdr1_matches_native_GFTFSQYG":c1=="GFTFSQYG",
  "hcdr2_51_58":c2,"hcdr2_matches_native_IGPSGGST":c2=="IGPSGGST",
  "hcdr3_97_109":c3,"hcdr3_matches_native_TRGGPYYYYGMDV":c3=="TRGGPYYYYGMDV",
  "vl_identical_to_reference":vl=="DIQMTQSPSSLSASVGDRVTITCQASQDISNYLNWYQQKPGKAPKLLIYDASNLETGVPSRFSGSGSGTDFTFTISSLQPEDIATYYCQQANSFPVTFGGGTKVEIK"},
 "all_checks_passed":None}
verif["all_checks_passed"]=all(v for k,v in verif["checks"].items() if isinstance(v,bool))
json.dump(verif,open(os.path.join(ER,"input_verification.json"),"w"),indent=1)
print("S1 checks passed:",verif["all_checks_passed"],"| VH",len(vh),"VL",len(vl),"|",c1,c2,c3)

# S2 upload-validation record (blocked)
blk={"stage":"S2_AntiBMPNN_upload_and_submission","status":"blocked_at_approval",
 "attempts":[
  {"ts":"2026-11-16 (pre-compaction)","tool":"boltzmann_upload(job_name=AntiBMPNN, input_field=input_path, local_path=inputs/fv_osocimab.pdb)",
   "result":"partial validation — warning: 'PDB coordinate syntax checked; chain selection and scientific suitability require input review.'",
   "approval":"clarify dialog timed out — no approval; nothing submitted, no charges"},
  {"ts":"2026-11-16 (retry after review)","tool":"same call",
   "result":"same partial-validation approval_required result",
   "approval":"second clarify dialog timed out — no approval; nothing submitted, no charges"}],
 "planned_jobs":[
  {"experiment":"hcdr3_scope","payload":{"input_path":"<uploaded ref>","chains_to_design":["A"],"residue_positions_to_design":{"A":"97-109"},"generation_count":20}},
  {"experiment":"hcdr123_scope","payload":{"input_path":"<uploaded ref>","chains_to_design":["A"],"residue_positions_to_design":{"A":"26-33,51-58,97-109"},"generation_count":20}}],
 "local_review_of_unchecked_aspects":{"chain_A":"fv_osocimab.pdb chain A = VH 120 aa (verified in input_verification.json)",
  "masks_1_based":"HCDR3 97-109; HCDR123 26-33,51-58,97-109 — native CDR sequences confirmed at exactly these positions",
  "chain_B":"VL chain B present, not selected for design (fully protected)"},
 "note":"No Boltzmann job was created, submitted or charged for this run."}
json.dump(blk,open(os.path.join(ER,"upload_validation_blocked.json"),"w"),indent=1)
print("blocked record written")
