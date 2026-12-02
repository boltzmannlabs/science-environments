import json
R='/home/boltzmann10/new_agent_scienece_env/antibody_design/task_011_il17a_igdesign_cdr_redesign'
p=R+'/.execution/replacement_benchmark_comparison_v3.json'
d=json.load(open(p)); d['depends_on']=['S_boltz2_metrics','S_igdesign_hcdr3_aar','S_igdesign_hcdr123_aar']
json.dump(d,open(p,'w'),indent=2)
