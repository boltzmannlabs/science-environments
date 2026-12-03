from pathlib import Path
import numpy as np, json, csv
ENV=Path('/home/boltzmann10/new_agent_scienece_env/science-environments/environments/antibody_design')
R1=ENV/'results/task_008_egfr_scfv_design/run_001_antibmpnn_matched'
R2=ENV/'results/task_008_egfr_scfv_design/run_002_esmfold_proteinmpnn_evaluation'
OUT=Path('/home/boltzmann10/new_agent_scienece_env/antibody_design/task_008_egfr_scfv_design/egfr_results')
def parse_ca(path):
    ca={}
    for line in open(path):
        if line.startswith(('ATOM','HETATM')) and line[12:16].strip()=='CA':
            chain=line[21].strip(); resseq=int(line[22:26]); ca[(chain,resseq)]=np.array([float(line[30:38]),float(line[38:46]),float(line[46:54])])
    return ca
CHAIN='A'; EG='B'
def imetrics(comp):
    ab=parse_ca(comp); S=np.stack([ab[(CHAIN,i)] for i in range(1,242)]); E=np.stack([ab[(EG,i)] for i in range(1,614)])
    # heavy-atom contact proxy with CA is weak; use all heavy atoms for clashes
    D=cdist_all(S,E)
def cdist_all(S,E):
    from scipy.spatial.distance import cdist
    return cdist(S,E)
# Redo with proper distance from CA of one chain to heavy atoms of other
def parse_atoms(path):
    atoms={}
    for line in open(path):
        if line.startswith(('ATOM','HETATM')):
            chain=line[21].strip(); resseq=int(line[22:26]); atoms.setdefault((chain,resseq),[]).append(np.array([float(line[30:38]),float(line[38:46]),float(line[46:54])]))
    return atoms
from scipy.spatial.distance import cdist
def metrics(comp):
    ab=parse_atoms(comp)
    scfv_ca={i:ab[(CHAIN,i)] for i in range(1,242)}
    eg_heavy={}
    for (c,r),v in ab.items():
        if c==EG: eg_heavy[r]=v
    # CA-CA distance matrix for geometry
    S=np.stack([ab[(CHAIN,i)][0] for i in range(1,242)]); E=np.stack([ab[(EG,i)][0] for i in range(1,614)]); D=cdist(S,E)
    contact=D.min(axis=1)<=4.0
    cdr=np.array(list(range(25,32))+list(range(51,56))+list(range(97,108))+list(range(158,169))+list(range(184,191))+list(range(223,232)))-1
    # heavy atom clash: any scFv heavy atom within 1.5A of any EGFR heavy atom
    slist=[]; elist=[]
    for i in range(1,242):
        for v in ab[(CHAIN,i)]: slist.append(v)
    for r in range(1,614):
        for v in ab[(EG,r)]: elist.append(v)
    Sh=np.stack(slist); Eh=np.stack(elist); Dh=cdist(Sh,Eh); clash=int((Dh<1.5).sum())
    # binding region: heavy atom contact <=4A
    bcontact=int((Dh.min(axis=1)<=4.0).sum())
    vh=S[0:119].mean(0); vl=S[134:241].mean(0); lnk=S[119:134].mean(0); v1=lnk-vh; v2=vl-lnk
    return {'binding_cdr_ca_contact_count':int(contact[cdr].sum()),'binding_cdr_ca_contact_fraction':float(contact[cdr].mean()),'interface_cdr_within8_count':int((D[cdr].min(axis=1)<=8).sum()),'interface_cdr_mean_ca_contact_A':float(D[cdr].min(axis=1).mean()),'binding_heavy_atom_contact_count_le4A':bcontact,'full_target_heavy_atom_clash_count_lt1.5A':clash,'domain_orientation_angle_deg':float(np.degrees(np.arccos(np.clip(np.dot(v1,v2)/(np.linalg.norm(v1)*np.linalg.norm(v2)),-1,1)))),'n_cdr_ca_positions':len(cdr)}
def ep(p):
    b={}
    for line in open(p):
        if line.startswith(('ATOM','HETATM')) and line[12:16].strip()=='CA': b[int(line[22:26])]=float(line[60:66])
    f=lambda lo,hi:float(np.mean(list(b[i] for i in range(lo,hi+1))))
    return {'vh':f(1,119),'vl':f(135,241),'linker':f(120,134),'whole':float(np.mean(list(b.values())))}
res={}
for cid in ['reference','s02','s06','s08','s14','s15','s18']:
    nm='reference' if cid=='reference' else f'cet_008_r1_{cid}'
    refp=R2/f'structures/reference_cetuximab_scFv__esmfold.pdb' if cid=='reference' else R2/f'structures/{nm}__esmfold.pdb'
    res[cid]={'interface':metrics(R1/f'structures/{nm}__scfv_egfr_boltz2.pdb'),'esmfold_plddt':ep(refp)}
with open(OUT/'missing_endpoint_metrics.json','w') as f: json.dump(res,f,indent=2)
print(json.dumps(res['reference'],indent=1))
