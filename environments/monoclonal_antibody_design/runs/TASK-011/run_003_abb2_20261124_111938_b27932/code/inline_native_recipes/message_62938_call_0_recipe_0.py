import json
REC='/home/boltzmann10/new_agent_scienece_env/antibody_design/task_011_il17a_igdesign_cdr_redesign/benchmark_recovery_20261126T050919Z'
p=REC+'/.execution/replacement_matched_v2.json'; d=json.load(open(p))
d['inputs'][0]['from_stage']='S_predictor_qualify_v1'
json.dump(d,open(p,'w'),indent=2)
print(d['inputs'][0])
