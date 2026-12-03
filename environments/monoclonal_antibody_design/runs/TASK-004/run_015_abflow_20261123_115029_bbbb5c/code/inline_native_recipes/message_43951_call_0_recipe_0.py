import sys, math
import numpy as np
sys.path.insert(0,'/home/boltzmann10/new_agent_scienece_env/science-environments/environments/antibody_design/src/task_004_lcat_reference_fab_cdrh3_reconstruction/run_005_epitope_abgen_antibmpnn_h3/code')
import build_gly_bridge_v6 as v6

R='/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task4_subagent/task_004_lcat_reference_fab_cdrh3_reconstruction'
lines=v6.read_atoms(R+'/runs/s1_adapter/antibody_HL_masked.pdb')
bb={}
for l in lines:
    if l[21]=='C':
        k=l[22:27].strip(); n=l[12:16].strip()
        if n in ('N','CA','C'): bb.setdefault(k,{})[n]=np.array([float(l[30:38]),float(l[38:46]),float(l[46:54])])
A=bb['104']['CA']; B=bb['118']['CA']
tA=v6.np.linalg.norm(bb['104']['C']-A); tA=(bb['104']['C']-A)/np.linalg.norm(bb['104']['C']-A)
tB=(B-bb['118']['N'])/np.linalg.norm(B-bb['118']['N'])
env=[(l[22:27].strip(),l[12:16].strip(),np.array([float(l[30:38]),float(l[38:46]),float(l[46:54])])) for l in lines]
fw_P=np.array([a[2] for a in env])
local=((np.linalg.norm(fw_P-A,axis=1)<15)|(np.linalg.norm(fw_P-B,axis=1)<15))
fw_local=fw_P[local]
u=(B-A)/np.linalg.norm(B-A)
golden=math.pi*(3-math.sqrt(5))
fails=[]
for k in range(0,40,5):
    y=1-2*(k+0.5)/40; rad=math.sqrt(max(0,1-y*y)); th=golden*k
    nvec=np.array([rad*math.cos(th),y,rad*math.sin(th)])
    nvec=nvec-u*np.dot(nvec,u)
    if np.linalg.norm(nvec)<1e-6: continue
    nvec/=np.linalg.norm(nvec)
    for bump in (8.0,12.0,15.0):
        trace=v6.hermite_trace(A,tA,B,tB,nvec,bump,v6.N_RES+2)[1:-1]
        cas=v6.relax(trace.copy(),trace,A,B,fw_local,None)
        step=np.linalg.norm(np.diff(cas,axis=0),axis=1)
        a0=np.linalg.norm(cas[0]-A); a1=np.linalg.norm(cas[-1]-B)
        D=np.linalg.norm(cas[:,None,:]-cas[None,:,:],axis=2)
        adj=np.abs(np.arange(v6.N_RES)[:,None]-np.arange(v6.N_RES)[None,:])
        selfmin=D[adj>=2].min()
        fails.append((k,bump,round(step.min(),2),round(step.max(),2),round(a0,2),round(a1,2),round(selfmin,2)))
for f in fails: print('dir,bump,stepmin,stepmax,a0,a1,selfmin:',f)
