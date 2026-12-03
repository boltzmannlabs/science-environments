import sys
sys.path.insert(0,'/home/boltzmann10/new_agent_scienece_env/antibody_design/src/task_018_iggm_paired_cdr_sequence_structure_codesign/run_001_subagent_20261128T051639Z/code')
import evaluate_candidates as ec
import numpy as np
from Bio.PDB import PDBParser
raw='/home/boltzmann10/new_agent_scienece_env/antibody_design/src/task_018_iggm_paired_cdr_sequence_structure_codesign/run_001_subagent_20261128T051639Z/raw'
model=PDBParser(QUIET=True).get_structure('c',f'{raw}/wfA_seed_20261128/8tbq_sns101_allcdr_design_0.pdb')[0]
nat=PDBParser(QUIET=True).get_structure('n',ec.NATIVE_REF)[0]
fwH=set(range(1,123))-ec.H_CDR; fwL=set(range(1,108))-ec.L_CDR
for cid,res in [('H',fwH),('L',fwL)]:
 x=ec.backbone_coords(model[cid],res); y=ec.backbone_coords(nat[cid],res)
 print(cid,'model',None if x is None else x.shape,'nat',None if y is None else y.shape)
pm=np.vstack([ec.backbone_coords(model['H'],fwH),ec.backbone_coords(model['L'],fwL)])
qn=np.vstack([ec.backbone_coords(nat['H'],fwH),ec.backbone_coords(nat['L'],fwL)])
print('pm',pm.shape,'qn',qn.shape)
