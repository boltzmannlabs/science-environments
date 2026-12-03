import json
R='/home/boltzmann10/new_agent_scienece_env/antibody_design/task_011_il17a_igdesign_cdr_redesign'
p=R+'/.execution/replacement_benchmark_comparison_v3.json'
d=json.load(open(p))
d['inputs'][2]['path']='results/raw/boltz2_metrics.json'
json.dump(d,open(p,'w'),indent=2)
print(json.dumps(d['inputs'][2]))
