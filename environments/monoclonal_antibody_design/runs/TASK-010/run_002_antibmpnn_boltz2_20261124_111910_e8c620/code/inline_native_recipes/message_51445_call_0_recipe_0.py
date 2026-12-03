import json
R='/home/boltzmann10/new_agent_scienece_env/antibody_design/task_010_chimera_epitope_conditioned_cdr_design'
p=R+'/.execution/w1s2_replacement.json'
new=json.load(open(p))
new['outputs'][0]['role']='pred_pt_dir'
json.dump(new, open(p,'w'), indent=2)
print('fixed:', [o['role'] for o in new['outputs']])