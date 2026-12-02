import sys, math
import numpy as np
sys.path.insert(0,'/home/boltzmann10/new_agent_scienece_env/science-environments/environments/antibody_design/src/task_004_lcat_reference_fab_cdrh3_reconstruction/run_005_epitope_abgen_antibmpnn_h3/code')
import build_gly_bridge_v5 as v5

lines=v5.read_atoms('/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task4_subagent/task_004_lcat_reference_fab_cdrh3_reconstruction/runs/s1_adapter/antibody_HL_masked.pdb')
bb={}
for l in lines:
    if l[21]=='C':
        k=l[22:27].strip(); n=l[12:16].strip()
        if n in ('N','CA','C'): bb.setdefault(k,{})[n]=np.array([float(l[30:38]),float(l[38:46]),float(l[46:54])])
A=bb['104']['CA']; B=bb['118']['CA']
tA=(bb['104']['C']-A); tA/=np.linalg.norm(tA)
tB=(B-bb['118']['N']); tB/=np.linalg.norm(tB)
env=[(l[22:27].strip(),l[12:16].strip(),np.array([float(l[30:38]),float(l[38:46]),float(l[46:54])])) for l in lines]
fw_P=np.array([a[2] for a in env])
local=(np.linalg.norm(fw_P-A,axis=1)<15)|(np.linalg.norm(fw_P-B,axis=1)<15)
fw_local=fw_P[local]
u=(B-A)/np.linalg.norm(B-A)

golden=math.pi*(3-math.sqrt(5))
for k in range(0,40,8):
    y=1-2*(k+0.5)/40; rad=math.sqrt(max(0,1-y*y)); th=golden*k
    nvec=np.array([rad*math.cos(th),y,rad*math.sin(th)])
    nvec=nvec-u*np.dot(nvec,u)
    if np.linalg.norm(nvec)<1e-6: continue
    nvec/=np.linalg.norm(nvec)
    cas0=v5.hermite_init(A,tA,B,tB,nvec,8.0,v5.N_RES+2)[1:-1]
    cas=v5.relax(cas0,A,B,fw_local,None)
    step=np.linalg.norm(np.diff(cas,axis=0),axis=1)
    # intra-loop self min distance between non-adjacent residues
    D=np.linalg.norm(cas[:,None,:]-cas[None,:,:],axis=2)
    np.fill_diagonal(D,1e9)
    for i in range(v5.N_RES-2):
        for j in range(i+1,v5.N_RES):
            if j-i==1: D[i,j]=D[j,i]=1e9
    selfmin=D.min()
    print(f'dir{k}: step min/max {step.min():.2f}/{step.max():.2f} anchor {np.linalg.norm(cas[0]-A):.2f}/{np.linalg.norm(cas[-1]-B):.2f} self-min {selfmin:.2f}')
