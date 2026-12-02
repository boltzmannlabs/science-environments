import sys, numpy as np
sys.path.insert(0,'/home/boltzmann10/new_agent_scienece_env/antibody_design/task_018_iggm_paired_cdr_sequence_structure_codesign/run_001_subagent_20261128T051639Z/code')
import evaluate_candidates as ec
from Bio.PDB import PDBParser
R='/home/boltzmann10/new_agent_scienece_env/antibody_design/task_018_iggm_paired_cdr_sequence_structure_codesign/run_001_subagent_20261128T051639Z'
model=PDBParser(QUIET=True).get_structure('c',f'{R}/raw/wfA_seed_20261128/8tbq_sns101_allcdr_design_0.pdb')[0]
nat=PDBParser(QUIET=True).get_structure('n',ec.NATIVE_REF)[0]
fwH=set(range(1,123))-ec.H_CDR; fwL=set(range(1,108))-ec.L_CDR
pm=np.vstack([ec.backbone(model['H'],fwH),ec.backbone(model['L'],fwL)])
qn=np.vstack([ec.backbone(nat['H'],fwH),ec.backbone(nat['L'],fwL)])
print('shapes',pm.shape,qn.shape)
R_,t=ec.kabsch(pm,qn)
pr=pm@R_.T+t
print('framework RMSD after fit',np.sqrt(np.mean(np.sum((pr-qn)**2,axis=1))))
print('model centroid',pm.mean(0),'nat centroid',qn.mean(0))
print('model coord range',pm.min(0),pm.max(0))
