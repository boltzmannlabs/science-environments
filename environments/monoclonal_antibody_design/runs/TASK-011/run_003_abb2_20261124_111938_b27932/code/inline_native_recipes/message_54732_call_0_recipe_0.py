import json
p='/home/boltzmann10/new_agent_scienece_env/antibody_design/task_011_il17a_igdesign_cdr_redesign/.execution/replacement_boltz2_predict_v3.json'
d=json.load(open(p))
d['version']='3'
d['tool']='Boltz2 2.2.1 local (file-manifest evidence re-registration of executed artifacts and remote job receipts)'
json.dump(d,open(p,'w'),indent=2)
print(d['version'], d['tool'][:60])
