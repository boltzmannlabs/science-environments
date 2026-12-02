import sys
sys.path.insert(0,'/home/boltzmann10/new_agent_scienece_env/antibody_design/src/task_018_iggm_paired_cdr_sequence_structure_codesign/run_001_subagent_20261128T051639Z/code')
import evaluate_candidates as ec
from Bio.PDB import PDBParser
raw='/home/boltzmann10/new_agent_scienece_env/antibody_design/src/task_018_iggm_paired_cdr_sequence_structure_codesign/run_001_subagent_20261128T051639Z/raw'
p=f'{raw}/wfA_seed_20261128/8tbq_sns101_allcdr_design_0.pdb'
s=PDBParser(QUIET=True).get_structure('c',p)[0]
for cid in ['H','L']:
 ids=[r.id[1] for r in s[cid]]
 print(cid,'first',ids[:5],'last',ids[-5:],'n',len(ids))
 invalid=[(r.id[1],list(r.get_atoms())[0].name) for r in s[cid] if 'O' not in r]
 print(' missing O count',len(invalid),'examples',invalid[:10])
