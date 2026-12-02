import json, shutil, os, numpy as np
ROOT='/home/boltzmann10/new_agent_scienece_env/antibody_design/task_015_il36r_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z'
PHASE=ROOT+'/alternatives_20261128T170632Z'
if not os.path.exists(PHASE+'/src/inputs/6u6u.pdb'):
    shutil.copyfile(ROOT+'/src/inputs/6u6u.pdb',PHASE+'/src/inputs/6u6u.pdb')
def parse_ca(path,ch):
    out={}
    for l in open(path):
        if l.startswith('ATOM') and l[21]==ch and l[12:16].strip()=='CA':
            out[int(l[22:26])]=(float(l[30:38]),float(l[38:46]),float(l[46:54]))
    return out
H=parse_ca(PHASE+'/src/inputs/6u6u.pdb','H')
R=parse_ca(PHASE+'/src/inputs/6u6u.pdb','R')
interface=[]
for rn,xyz in R.items():
    if min(np.linalg.norm(np.array(xyz)-np.array(v)) for v in H.values())<6.0:
        interface.append(rn)
interface=sorted(interface)
print('IL-36R interface residues (R author numbering, <6A CA):',interface)
json.dump({'interface_residues_R_author':interface,'cutoff_A':6.0,'atoms':'CA','count':len(interface)},
          open(PHASE+'/src/inputs/il36r_interface.json','w'),indent=2)
