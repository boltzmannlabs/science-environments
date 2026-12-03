# Confirm panel members and metrics have real values before evidence registration
import json
R='/home/boltzmann10/new_agent_scienece_env/antibody_design/task_011_il17a_igdesign_cdr_redesign'
p=json.load(open(R+'/results/raw/boltz2_panel.json'))
print('panel type',type(p), 'keys', list(p)[:8] if isinstance(p,dict) else len(p))
m=json.load(open(R+'/results/raw/boltz2_metrics.json'))
print('metrics results count:',len(m['results']), 'native Fv:', m['results']['native_reference']['fv_scrmsd'])
