import json
R='/home/boltzmann10/new_agent_scienece_env/antibody_design/task_011_il17a_igdesign_cdr_redesign'
p=R+'/.execution/replacement_boltz2_metrics_v3.json'
d=json.load(open(p))
d['inputs']=[
 {"from_stage":"S_boltz2_predict","path":"results/structures"},
 {"path":"inputs/6ppg.pdb","sha256":"7f7a19d44452c1e5014586cd208b7c587af152af8fe7abbbfd161f79a512a93f"},
 {"from_stage":"S_boltz2_panel","path":"results/raw/boltz2_panel.json"}
]
d['depends_on']=['S_boltz2_predict','S_boltz2_panel']
json.dump(d,open(p,'w'),indent=2)
