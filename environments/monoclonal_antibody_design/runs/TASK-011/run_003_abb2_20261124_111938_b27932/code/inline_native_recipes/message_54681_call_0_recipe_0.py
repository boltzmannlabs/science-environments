import json
R='/home/boltzmann10/new_agent_scienece_env/antibody_design/task_011_il17a_igdesign_cdr_redesign'
p=R+'/.execution/evidence_predict_v2.json'
d=json.load(open(p)); d['artifacts']=json.load(open(R+'/.execution/arts_predict.json'))
open(p,'w').write(json.dumps(d,indent=2))
print('artifacts',len(d['artifacts']))
