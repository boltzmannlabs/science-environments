import json
R='/home/boltzmann10/new_agent_scienece_env/antibody_design/task_011_il17a_igdesign_cdr_redesign'
jm=json.load(open(R+'/results/raw/boltz2_job_map.json'))
print(json.dumps(jm, indent=1)[:3000])
