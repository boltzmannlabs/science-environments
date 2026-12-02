# Extract H5 sequences (35TL chains B=VH, C=VL) for the reconstruction control
import sys
sys.path.insert(0, '/home/boltzmann10/new_agent_scienece_env/science-environments/environments/antibody_design/src/task_002_pdl1_epitope_targeted_scfv_design/run1_epitope_abgen/code')
from prep_design_inputs import parse_protein, THREE2ONE
res = parse_protein('35TL.pdb')
vh = ''.join(THREE2ONE[r['resn']] for k, r in res.items() if k[0]=='B')
vl = ''.join(THREE2ONE[r['resn']] for k, r in res.items() if k[0]=='C')
ag = ''.join(THREE2ONE[r['resn']] for k, r in res.items() if k[0]=='A')
print('H5 VH:', vh); print('H5 VL:', vl); print('PD-L1 (35TL A):', ag)
import json
json.dump({'vh':vh,'vl':vl,'ag':ag}, open('h5_sequences.json','w'))
