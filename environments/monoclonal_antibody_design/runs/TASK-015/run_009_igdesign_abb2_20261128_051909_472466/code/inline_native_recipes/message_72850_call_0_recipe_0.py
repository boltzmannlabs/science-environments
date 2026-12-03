import json, shutil, hashlib, os
ROOT='/home/boltzmann10/new_agent_scienece_env/antibody_design/task_015_il36r_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z'
PHASE=ROOT+'/alternatives_20261128T170632Z'
# copy verified driver
shutil.copyfile(ROOT+'/src/code/run_igdesign.py',PHASE+'/src/code/run_igdesign.py')
# derive IL-36R interface residues from 6u6u H/R contacts (CA distance < 6A), in R author numbering
import re
def parse_ca(path,ch):
    out={}
    for l in open(path):
        if l.startswith('ATOM') and l[21]==ch and l[12:16].strip()=='CA':
            rn=int(l[22:26]); out[rn]=(float(l[30:38]),float(l[38:46]),float(l[46:54]))
    return out
import numpy as np
H=parse_ca(PHASE+'/src/inputs/6u6u.pdb','H') if os.path.exists(PHASE+'/src/inputs/6u6u.pdb') else None
if H is None:
    shutil.copyfile(ROOT+'/src/inputs/6u6u.pdb',PHASE+'/src/inputs/6u6u.pdb'); H=parse_ca(PHASE+'/src/inputs/6u6u.pdb','H')
R=parse_ca(PHASE+'/src/inputs/6u6u.pdb','R')
 interface=[]
for rn,xyz in R.items():
    if min(np.linalg.norm(np.array(xyz)-np.array(v)) for v in H.values())<6.0: interface.append(rn)
interface=sorted(interface)
print('IL-36R interface residues (R author numbering):',interface)
