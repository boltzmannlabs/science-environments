import json
p='/home/boltzmann10/agent_scientist_boltpro_tols_scitenist_modify/science-environments/environments/antibody_design/src/task_002_pdl1_epitope_targeted_scfv_design/outputs/novelty_recomputed.json'
d=json.load(open(p)); print(sorted(d['candidates']))
