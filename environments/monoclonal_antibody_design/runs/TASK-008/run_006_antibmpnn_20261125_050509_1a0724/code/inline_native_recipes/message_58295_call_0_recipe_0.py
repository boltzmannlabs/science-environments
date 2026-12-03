from pathlib import Path
import numpy as np, json
from scipy.spatial.distance import cdist
ENV=Path('/home/boltzmann10/new_agent_scienece_env/science-environments/environments/antibody_design')
R1=ENV/'results/task_008_egfr_scfv_design/run_001_antibmpnn_matched'
R2=ENV/'results/task_008_egfr_scfv_design/run_002_esmfold_proteinmpnn_evaluation'
OUT=Path('/home/boltzmann10/new_agent_scienece_env/antibody_design/task_008_egfr_scfv_design/egfr_results')
def parse_pdb(path):
    ca={}
    for line in open(path):
        if line.startswith(('ATOM','HETATM')) and line[12:16].strip()=='CA':
            chain=line[21].strip(); resseq=int(line[22:26]); ca[(chain,resseq)]=np.array([float(line[30:38]),float(line[38:46]),float(line[46:54])])
    return ca
CHAIN='A'; EG='B'; VH=(1,119); LINK=(120,134); VL=(135,241)
def imetrics(comp):
    ab=parse_pdb(comp); S=np.stack([ab[(CHAIN,i)] for i in range(1,242)]); E=np.stack([ab[(EG,i)] for i in range(1,614)]); D=cdist(S,E)
    contact=D.min(axis=1)<=4.0
    cdr=np.array(list(range(25,32))+list(range(51,56))+list(range(97,108))+list(range(158,169))+list(range(184,191))+list(range(223,232)))-1
    vh=S[0:119].mean(axis=0); vl=S[134:241].mean(axis=0); lnk=S[119:134].mean(axis=0); v1=lnk-vh; v2=vl-lnk
    return {'binding_cdr_contact_count':int(contact[cdr].sum()),'binding_cdr_contact_fraction':float(contact[cdr].mean()),'interface_cdr_within8_count':int((D[cdr].min(axis=1)<=8).sum()),'interface_cdr_mean_contact_A':float(D[cdr].min(axis=1).mean()),'full_target_clash_ca_count_lt2A':int((D.min(axis=1)<2).sum()),'domain_orientation_angle_deg':float(np.degrees(np.arccos(np.clip(np.dot(v1,v2)/(np.linalg.norm(v1)*np.linalg.norm(v2)),-1,1)))),'n_cdr_positions':len(cdr)}
def ep(p):
    b={}
    for line in open(p):
        if line.startswith(('ATOM','HETATM')) and line[12:16].strip()=='CA':
            b[int(line[22:26])]=float(line[60:66])
    f=lambda lo,hi:float(np.mean(list(b[i] for i in range(lo,hi+1))))
    return {'vh':f(*VH),'vl':f(*VL),'linker':f(*LINK),'whole':float(np.mean(list(b.values())))}
res={}
for cid in ['reference','s02','s06','s08','s14','s15','s18']:
    nm='reference' if cid=='reference' else f'cet_008_r1_{cid}'
    refp=R2/f'structures/reference_cetuximab_scFv__esmfold.pdb' if cid=='reference' else R2/f'structures/{nm}__esmfold.pdb'
    res[cid]={'interface':imetrics(R1/f'structures/{nm}__scfv_egfr_boltz2.pdb'),'esmfold_plddt':ep(refp)}
with open(OUT/'missing_endpoint_metrics.json','w') as f: json.dump(res,f,indent=2)
print(json.dumps(res,indent=1))
