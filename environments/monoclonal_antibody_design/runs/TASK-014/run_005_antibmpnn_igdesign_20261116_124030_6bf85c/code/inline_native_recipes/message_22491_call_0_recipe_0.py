# Diagnose: chain mapping + echo failure + expected ~1A framework agreement
import json, os
import numpy as np
A="/home/boltzmann10/new_agent_scienece_env/science-environments/environments/antibody_design"
R1=os.path.join(A,"results/task_014_fxi_igdesign_cdr_redesign/run_001_antibmpnn_fixed_backbone")
R2=os.path.join(A,"results/task_014_fxi_igdesign_cdr_redesign/run_002_igdesign_native_reconstruction")
def ca(path):
    d={}
    for line in open(path):
        if line.startswith("ATOM") and line[12:16].strip()=="CA":
            ch=line[21]; num=int(line[22:26]); rn=line[17:20].strip()
            d.setdefault(ch,{})[num]=line[30:54]
    return d
ref=ca(os.path.join(R2,"raw/boltz2/reference/boltz_pdb/1_model_0.pdb"))
print("ref chains:", {c: (min(r), max(r), len(r)) for c,r in ref.items()})
for lbl in ("hcdr3_s02","hcdr3_s15"):
    m=ca(os.path.join(R1,"raw/boltz2",lbl,"boltz_pdb/boltz_pdb/1_model_0.pdb"))
    print(lbl, {c: (min(r), max(r), len(r)) for c,r in m.items()})
# check the failed echo: which label mismatched?
echo=json.load(open(os.path.join(R1,"raw/boltz2/sequence_echo_report.json")))
for k,v in echo.items():
    if not (v["vh_match"] and v["vl_match"]): print("ECHO FAIL:", k, v)
