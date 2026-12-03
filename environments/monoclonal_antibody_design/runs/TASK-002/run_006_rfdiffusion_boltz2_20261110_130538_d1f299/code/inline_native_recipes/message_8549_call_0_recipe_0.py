import json
p='/home/boltzmann10/agent_scientist_boltpro_tols_scitenist_modify/science-environments/environments/antibody_design/src/task_002_pdl1_epitope_targeted_scfv_design/outputs/rfantibody_candidates.json'
d=json.load(open(p)); print([x['id'] for x in d])