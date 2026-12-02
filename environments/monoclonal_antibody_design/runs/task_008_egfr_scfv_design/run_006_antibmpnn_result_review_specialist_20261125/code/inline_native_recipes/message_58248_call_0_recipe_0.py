from pathlib import Path
import numpy as np
import pandas as pd
from scipy.spatial.distance import cdist

ENV = Path('/home/boltzmann10/new_agent_scienece_env/science-environments/environments/antibody_design')
R1 = ENV/'results/task_008_egfr_scfv_design/run_001_antibmpnn_matched'
R2 = ENV/'results/task_008_egfr_scfv_design/run_002_esmfold_proteinmpnn_evaluation'
OUT = Path('/home/boltzmann10/new_agent_scienece_env/antibody_design/task_008_egfr_scfv_design/egfr_results')

# Parse PDB CA atoms
def parse_pdb(path):
    d={}
    for line in open(path):
        if line.startswith(('ATOM','HETATM')) and line[12:16].strip()=='CA':
            resname=line[17:20].strip()
            chain=line[21].strip()
            resseq=int(line[22:26])
            x=float(line[30:38]); y=float(line[38:46]); z=float(line[46:54])
            d[(chain,resseq)]=np.array([x,y,z])
    return d

# Test on one complex
p=parse_pdb(R1/'structures/reference__scfv_egfr_boltz2.pdb')
chains=sorted(set(k[0] for k in p))
print('complex chains:',chains)
for c in chains:
    idx=sorted(k[1] for k in p if k[0]==c)
    print(c,len(idx),idx[:5],idx[-5:])

# ESMFold single chain
q=parse_pdb(R2/'structures/reference_cetuximab_scFv__esmfold.pdb')
chains2=sorted(set(k[0] for k in q))
print('esmfold chains:',chains2)
for c in chains2:
    idx=sorted(k[1] for k in q if k[0]==c)
    print(c,len(idx))
