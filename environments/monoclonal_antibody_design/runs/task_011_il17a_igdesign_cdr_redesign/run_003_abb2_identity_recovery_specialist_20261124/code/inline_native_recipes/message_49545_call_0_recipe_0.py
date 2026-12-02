import json, subprocess, os
jm = json.load(open('/home/boltzmann10/new_agent_scienece_env/antibody_design/task_011_il17a_igdesign_cdr_redesign/results/raw/boltz2_job_map.json'))
# replacement for failed native job
jm['invalid_excluded'].append({"member_id":"native_reference","doc_id":"6b05a6331715676d03405c49","experiment_name":"Boltz-2 - 20261124-145857Z - d89ba2","reason":"service-side empty PDB output; retried by service path also failed once; linked replacement 6b05b0b57fb17f3eac9cba1e succeeded"})
jm['jobs']['native_reference'] = {"doc_id":"6b05b0b57fb17f3eac9cba1e","experiment_name":"Boltz-2 - 20261124-154348Z - ddf0a9","replaces":"6b05a6331715676d03405c49"}
json.dump(jm, open('/home/boltzmann10/new_agent_scienece_env/antibody_design/task_011_il17a_igdesign_cdr_redesign/results/raw/boltz2_job_map.json','w'), indent=1)
print("job map updated:", len(jm['jobs']), "valid")