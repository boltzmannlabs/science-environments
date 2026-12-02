import json, os
A="/home/boltzmann10/new_agent_scienece_env/science-environments/environments/antibody_design"
RES=os.path.join(A,"results/task_014_fxi_igdesign_cdr_redesign/run_001_antibmpnn_fixed_backbone")
SUB=os.path.join(A,"src/task_014_fxi_igdesign_cdr_redesign/run_001_antibmpnn_fixed_backbone/inputs/submitted_requests/boltz2")
d=json.load(open(os.path.join(RES,"mask_gate_results.json")))
for r in d["rows"]["hcdr123_scope"]:
    if r["candidate_id"]=="t014r001_hcdr123_scope_s05":
        json.dump({"Protein_Sequences":[r["vh"],r["vl"]]},open(os.path.join(SUB,"boltz2_t014r001_hcdr123_scope_s05.json"),"w"),indent=1)
        print("payload written for s05")
# also update selected_candidates.json to reflect the actual evaluated set
sel=json.load(open(os.path.join(RES,"selected_candidates.json")))
rows={r["candidate_id"]:r for r in d["rows"]["hcdr123_scope"]}
new=[]
for c in sel["hcdr123_scope"]:
    if c["candidate_id"]=="t014r001_hcdr123_scope_s17":
        r=rows["t014r001_hcdr123_scope_s05"]
        import hashlib
        NATIVE={"hcdr1":"GFTFSQYG","hcdr2":"IGPSGGST","hcdr3":"TRGGPYYYYGMDV"}
        new.append({"candidate_id":r["candidate_id"],"rank":5,"sample":r["sample"],"vh":r["vh"],"vl":r["vl"],
                    "cdrs":r["cdrs"],"n_substitutions":r["n_substitutions"],
                    "per_cdr_aar":{k:round(sum(a==b for a,b in zip(r["cdrs"][k],NATIVE[k]))/len(NATIVE[k]),4) for k in NATIVE},
                    "designed_scope_aar":r["designed_scope_aar"],"scrmpnn_score":r["scrmpnn_score"],
                    "global_score":r["global_score"],
                    "sequence_hash":hashlib.sha256((r["vh"]+"|"+r["vl"]).encode()).hexdigest()[:16],
                    "replaced":"t014r001_hcdr123_scope_s17 (ambiguous submission, no doc_id)"})
    else:
        new.append(c)
sel["hcdr123_scope"]=new
json.dump(sel,open(os.path.join(RES,"selected_candidates.json"),"w"),indent=1)
print("selected_candidates updated")
