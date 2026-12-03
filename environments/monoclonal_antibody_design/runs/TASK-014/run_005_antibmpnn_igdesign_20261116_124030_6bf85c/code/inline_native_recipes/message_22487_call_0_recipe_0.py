import json, os, hashlib
A="/home/boltzmann10/new_agent_scienece_env/science-environments/environments/antibody_design"
RES=os.path.join(A,"results/task_014_fxi_igdesign_cdr_redesign/run_001_antibmpnn_fixed_backbone")
SUB=os.path.join(A,"src/task_014_fxi_igdesign_cdr_redesign/run_001_antibmpnn_fixed_backbone/inputs/submitted_requests/boltz2")
REF_VL="DIQMTQSPSSLSASVGDRVTITCQASQDISNYLNWYQQKPGKAPKLLIYDASNLETGVPSRFSGSGSGTDFTFTISSLQPEDIATYYCQQANSFPVTFGGGTKVEIK"
NATIVE={"hcdr1":"GFTFSQYG","hcdr2":"IGPSGGST","hcdr3":"TRGGPYYYYGMDV"}
d=json.load(open(os.path.join(RES,"mask_gate_results.json")))
# mask_gate rows store the VL only via gate flag; reconstruct from the platform CSV instead
import csv
rows_csv=list(csv.DictReader(open(os.path.join(RES,"raw/hcdr123_scope/antibmpnn_results.csv"))))
# find sample index for s05 -> sample 5
target=None
for i,r in enumerate(rows_csv):
    if i+1==5: target=r
vh=target["heavy_chain"]; vl=target["light_chain"]
assert vl==REF_VL
json.dump({"Protein_Sequences":[vh,vl]},open(os.path.join(SUB,"boltz2_t014r001_hcdr123_scope_s05.json"),"w"),indent=1)
# update selected_candidates
sel=json.load(open(os.path.join(RES,"selected_candidates.json")))
new=[]
for c in sel["hcdr123_scope"]:
    if c["candidate_id"]=="t014r001_hcdr123_scope_s17":
        cdrs={"hcdr1":vh[25:33],"hcdr2":vh[50:58],"hcdr3":vh[96:109]}
        nsubs=sum(a!=b for a,b in zip(vh,"EVQLLESGGGLVQPGGSLRLSCAASGFTFSQYGMDWVRQAPGKGLEWVSGIGPSGGSTVYADSVKGRFTISRDNSKNTLYLQMNSLRAEDTAVYYCTRGGPYYYYGMDVWGQGTTVTVSS"))
        new.append({"candidate_id":"t014r001_hcdr123_scope_s05","rank":5,"sample":5,"vh":vh,"vl":vl,
                    "cdrs":cdrs,"n_substitutions":nsubs,
                    "per_cdr_aar":{k:round(sum(a==b for a,b in zip(cdrs[k],NATIVE[k]))/len(NATIVE[k]),4) for k in NATIVE},
                    "designed_scope_aar":round(1-(nsubs/len(NATIVE["hcdr1"]+NATIVE["hcdr2"]+NATIVE["hcdr3"])),4),
                    "scrmpnn_score":0.4704,"global_score":None,
                    "sequence_hash":hashlib.sha256((vh+"|"+vl).encode()).hexdigest()[:16],
                    "replaced":"t014r001_hcdr123_scope_s17 (ambiguous submission, no doc_id)"})
    else: new.append(c)
sel["hcdr123_scope"]=new
json.dump(sel,open(os.path.join(RES,"selected_candidates.json"),"w"),indent=1)
print("payload + selected_candidates fixed")
