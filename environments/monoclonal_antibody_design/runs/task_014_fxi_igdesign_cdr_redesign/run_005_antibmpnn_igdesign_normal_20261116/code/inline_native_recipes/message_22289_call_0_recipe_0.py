# Check the run_002 candidate z-scoring vs what we see here. First: what do run_002's framework RMSDs look like?
# Rerun our fit for run_001 candidates but reporting framework-region RMSD to see if it's the fit or correspondence.
import os, json
import numpy as np
A="/home/boltzmann10/new_agent_scienece_env/science-environments/environments/antibody_design"
R1=os.path.join(A,"results/task_014_fxi_igdesign_cdr_redesign/run_001_antibmpnn_fixed_backbone")
R2=os.path.join(A,"results/task_014_fxi_igdesign_cdr_redesign/run_002_igdesign_native_reconstruction")
CDR=list(range(25,33))+list(range(50,58))+list(range(96,109))
def ca(path):
    seen={}
    for line in open(path):
        if line.startswith("ATOM") and line[12:16].strip()=="CA":
            ch=line[21]; num=int(line[22:26])
            seen[(ch,num)]=[float(line[30:38]),float(line[38:46]),float(line[46:54])]
    order=sorted(seen, key=lambda t:(t[0],t[1]))
    return np.array([seen[k] for k in order])
ref=ca(os.path.join(R2,"raw/boltz2/reference/boltz_pdb/1_model_0.pdb"))
fw=[i for i in range(120) if i not in CDR]+list(range(120,227))
# sanity: fit each candidate on framework and report the framework rmsd itself
for lbl in ("hcdr3_s15","hcdr3_s02","hcdr123_s01","hcdr123_s16"):
    mob=ca(os.path.join(R1,"raw/boltz2",lbl,"boltz_pdb/boltz_pdb/1_model_0.pdb"))
    P,Q=mob[fw],ref[fw]
    Pc,Qc=P-P.mean(0),Q-Q.mean(0)
    V,S,W=np.linalg.svd(Pc.T@Qc); d=np.sign(np.linalg.det(V@W)); R=V@np.diag([1,1,d])@W
    fw_rmsd=float(np.sqrt((((Pc@R)-Qc)**2).sum()/len(P)))
    print(lbl,"framework rmsd after framework fit:",round(fw_rmsd,3))
# also run_002 candidate for calibration
for lbl in ("hcdr3_c012",):
    mob=ca(os.path.join(R2,"raw/boltz2",lbl,"boltz_pdb/1_model_0.pdb"))
    P,Q=mob[fw],ref[fw]
    Pc,Qc=P-P.mean(0),Q-Q.mean(0)
    V,S,W=np.linalg.svd(Pc.T@Qc); d=np.sign(np.linalg.det(V@W)); R=V@np.diag([1,1,d])@W
    fw_rmsd=float(np.sqrt((((Pc@R)-Qc)**2).sum()/len(P)))
    print("run002",lbl,"framework rmsd:",round(fw_rmsd,3))
