# regenerate echo report with v3 model
import json, os
A="/home/boltzmann10/new_agent_scienece_env/science-environments/environments/antibody_design"
R1=os.path.join(A,"results/task_014_fxi_igdesign_cdr_redesign/run_001_antibmpnn_fixed_backbone")
SUB=os.path.join(A,"src/task_014_fxi_igdesign_cdr_redesign/run_001_antibmpnn_fixed_backbone/inputs/submitted_requests/boltz2")
T={'ALA':'A','ARG':'R','ASN':'N','ASP':'D','CYS':'C','GLN':'Q','GLU':'E','GLY':'G','HIS':'H','ILE':'I','LEU':'L','LYS':'K','MET':'M','PHE':'F','PRO':'P','SER':'S','THR':'T','TRP':'W','TYR':'Y','VAL':'V'}
LABELS={"hcdr3_s02":"t014r001_hcdr3_scope_s02","hcdr3_s15":"t014r001_hcdr3_scope_s15","hcdr3_s16":"t014r001_hcdr3_scope_s16","hcdr3_s11":"t014r001_hcdr3_scope_s11","hcdr3_s01":"t014r001_hcdr3_scope_s01","hcdr123_s02":"t014r001_hcdr123_scope_s02","hcdr123_s01":"t014r001_hcdr123_scope_s01","hcdr123_s13":"t014r001_hcdr123_scope_s13","hcdr123_s16":"t014r001_hcdr123_scope_s16","hcdr123_s05":"t014r001_hcdr123_scope_s05"}
REF_VL="DIQMTQSPSSLSASVGDRVTITCQASQDISNYLNWYQQKPGKAPKLLIYDASNLETGVPSRFSGSGSGTDFTFTISSLQPEDIATYYCQQANSFPVTFGGGTKVEIK"
echo={}
for lbl,cid in LABELS.items():
    payload=json.load(open(os.path.join(SUB,f"boltz2_{cid}.json")))["Protein_Sequences"]
    ca={}
    for line in open(os.path.join(R1,"raw/boltz2",lbl,"boltz_pdb/boltz_pdb/1_model_0.pdb")):
        if line.startswith("ATOM") and line[12:16].strip()=="CA":
            ca.setdefault(line[21],{})[int(line[22:26])]=T.get(line[17:20].strip(),'X')
    mvh="".join(ca['A'][i] for i in sorted(ca['A'])); mvl="".join(ca['B'][i] for i in sorted(ca['B']))
    echo[lbl]={"vh_match":mvh==payload[0],"vl_match":mvl==payload[1],"vl_matches_reference":mvl==REF_VL}
json.dump(echo,open(os.path.join(R1,"raw/boltz2/sequence_echo_report.json"),"w"),indent=1)
n=sum(1 for e in echo.values() if e["vh_match"] and e["vl_match"])
print(f"echo {n}/10 exact — all pass: {n==10}")
# also refresh the copied structure file
import shutil
shutil.copy(os.path.join(R1,"raw/boltz2/hcdr123_s13/boltz_pdb/boltz_pdb/1_model_0.pdb"), os.path.join(R1,"structures/hcdr123_s13.pdb"))
print("structures/hcdr123_s13.pdb refreshed with v3 model")
