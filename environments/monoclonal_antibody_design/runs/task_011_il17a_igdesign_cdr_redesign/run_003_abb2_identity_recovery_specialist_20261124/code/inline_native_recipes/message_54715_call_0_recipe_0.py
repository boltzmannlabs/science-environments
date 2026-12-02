import json
p='/home/boltzmann10/new_agent_scienece_env/antibody_design/task_011_il17a_igdesign_cdr_redesign/.execution/replacement_boltz2_predict_v2.json'
d=json.load(open(p)); d['id']='S_boltz2_predict_v3'
d['outputs']=[{"path":"results/raw/boltz2_structures_manifest_v2.json"},{"path":"results/raw/boltz2_jobs_v2.json"}]
json.dump(d,open('/home/boltzmann10/new_agent_scienece_env/antibody_design/task_011_il17a_igdesign_cdr_redesign/.execution/replacement_boltz2_predict_v3.json','w'),indent=2)
print(json.dumps(d['outputs']))
