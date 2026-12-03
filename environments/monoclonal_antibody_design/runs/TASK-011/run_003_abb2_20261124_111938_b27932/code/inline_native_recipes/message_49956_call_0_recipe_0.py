import json
p='/home/boltzmann10/new_agent_scienece_env/antibody_design/task_011_il17a_igdesign_cdr_redesign/results/raw/boltz2_job_map.json'
jm=json.load(open(p))
# b9cca3 was a native-seq duplicate (my transcription batch error), native control superseded it
jm['invalid_excluded'].append({"member_id":"igdesign_hcdr3_top1","doc_id":"6b05a6bc1715676d03405c6e","experiment_name":"Boltz-2 - 20261124-150114Z - b9cca3","reason":"payload transcription error: submitted the native VH instead of hcdr3_top1; sequence-verified against returned model; superseded by 6b05b3428b9d410520f9a52d"})
jm['jobs']['igdesign_hcdr3_top1']={"doc_id":"6b05b3428b9d410520f9a52d","experiment_name":"Boltz-2 - 20261124-155440Z - ada585","replaces":"6b05a6bc1715676d03405c6e"}
json.dump(jm,open(p,'w'),indent=1)
print("ok; jobs:",len(jm['jobs']),"excluded:",len(jm['invalid_excluded']))