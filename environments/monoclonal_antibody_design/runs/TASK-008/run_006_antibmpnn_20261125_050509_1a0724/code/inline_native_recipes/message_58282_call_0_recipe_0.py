from pathlib import Path
import numpy as np, json, csv
from scipy.spatial.distance import cdist

ENV = Path('/home/boltzmann10/new_agent_scienece_env/science-environments/environments/antibody_design')
R1 = ENV/'results/task_008_egfr_scfv_design/run_001_antibmpnn_matched'
R2 = ENV/'results/task_008_egfr_scfv_design/run_002_esmfold_proteinmpnn_evaluation'
OUT = Path('/home/boltzmann10/new_agent_scienece_env/antibody_design/task_008_egfr_scfv_design/egfr_results')
OUT.mkdir(parents=True, exist_ok=True)

def parse_pdb(path):
    ca={}
    for line in open(path):
        if line.startswith(('ATOM','HETATM')) and line[12:16].strip()=='CA':
            chain=line[21].strip(); resseq=int(line[22:26])
            ca[(chain,resseq)]=np.array([float(line[30:38]),float(line[38:46]),float(line[46:54])])
    return ca

# scFv chain A: VH 1-119, linker 120-134, VL 135-241 (241 total)
def domain_stats(pts, lo, hi):
    vals=[pts[(chainA, i)] for i in range(lo, hi+1)]
    arr=np.stack(vals)
    return arr

CHAIN='A'
EGFR_CHAIN='B'
VH=(1,119); LINK=(120,134); VL=(135,241)

def interface_metrics(complex_path):
    ab=parse_pdb(complex_path)
    scfv=[ab[(CHAIN,i)] for i in range(1,242)]
    egfr=[ab[(EGFR_CHAIN,i)] for i in range(1,614)]
    S=np.stack(scfv); E=np.stack(egfr)
    D=cdist(S,E)
    # nearest EGFR residue index per scFv (0-based -> resseq +1)
    nearest_eg=D.argmin(axis=1); nd=min(D.min(axis=1))
    # contact: scFv CA within 4.0 Ang of any EGFR CA
    contact=D.min(axis=1)<=4.0
    # binding-region contacts: VH CDR positions and VL CDR positions in scFv numbering
    # VH CDR1 26-32 -> scfv 25-31 ; CDR2 52-56 -> 51-55 ; CDR3 98-108 -> 97-107
    # VL CDR1 24-34 -> VL-local 23-33 -> scfv 135+23=158 .. 135+33=168
    # VL CDR2 50-56 -> scfv 135+49=184 .. 190
    # VL CDR3 89-97 -> scfv 135+88=223 .. 231
    cdr_ranges=list(range(25,32))+list(range(51,56))+list(range(97,108))+list(range(158,169))+list(range(184,191))+list(range(223,232))
    cdr_idx=np.array(cdr_ranges)-1  # 0-based
    cdr_contact=contact[cdr_idx]
    # interface geometry: count of VH CDR CA within 8A, mean distance of those
    cdr_near8=D[cdr_idx].min(axis=1)<=8.0
    # full-target clashes: any scFv CA within 2.0A of EGFR CA (excluding C-alpha overlap proxy)
    clash=(D.min(axis=1)<2.0).sum()
    # VH/VL/linker CA centroid distances
    vh=np.stack([S[i] for i in range(0,119)]); vl=np.stack([S[i] for i in range(134,241)]); lnk=np.stack([S[i] for i in range(119,134)])
    # domain orientation proxy: angle between VH centroid->linker centroid and linker centroid->VL centroid
    vhc=vh.mean(axis=0); vlcl=vl.mean(axis=0); lc=lnk.mean(axis=0)
    v1=lc-vhc; v2=vlcl-lc
    ang=float(np.degrees(np.arccos(np.clip(np.dot(v1,v2)/(np.linalg.norm(v1)*np.linalg.norm(v2)),-1,1))))
    return {
      'binding_cdr_contact_count': int(cdr_contact.sum()), 'binding_cdr_contact_fraction': float(cdr_contact.mean()),
      'interface_cdr_within8_count': int(cdr_near8.sum()), 'interface_cdr_mean_contact_A': float(D[cdr_idx].min(axis=1).mean()),
      'full_target_clash_ca_count_lt2A': int(clash),
      'domain_orientation_angle_deg': ang,
      'n_cdr_positions': len(cdr_idx)
    }

def esmfold_domain_plddt(pdb_path):
    # ESMFold PDB often has B-factor == pLDDT
    b={}
    for line in open(pdb_path):
        if line.startswith(('ATOM','HETATM')) and line[12:16].strip()=='CA':
            chain=line[21].strip(); resseq=int(line[22:26]); bf=float(line[60:66])
            b[(chain,resseq)]=bf
    vals=lambda lo,hi: np.array([b[(CHAIN,i)] for i in range(lo,hi+1)])
    return {'vh':float(vals(*VH).mean()), 'vl':float(vals(*VL).mean()), 'linker':float(vals(*LINK).mean()), 'whole':float(np.mean(list(b.values())))}

ids=['reference','s02','s06','s08','s14','s15','s18']
result={}
for cid in ids:
    name='reference' if cid=='reference' else f'cet_008_r1_{cid}'
    comp=R1/f'structures/{name}__scfv_egfr_boltz2.pdb'
    ef=R2/f'structures/{name}__esmfold.pdb'
    result[cid]={'interface':interface_metrics(comp),'esmfold_plddt':esmfold_domain_plddt(ef)}
with open(OUT/'missing_endpoint_metrics.json','w') as f: json.dump(result,f,indent=2)
print(json.dumps({k:{'interface':v['interface'],'plddt':v['esmfold_plddt']} for k,v in result.items()},indent=1))
