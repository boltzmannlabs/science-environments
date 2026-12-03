import json,glob
for p in sorted(glob.glob('/home/boltzmann10/new_agent_scienece_env/antibody_design/task_011_il17a_igdesign_cdr_redesign/research/records/*_record.json')):
    try:
        d=json.load(open(p))
        print(p.split('/')[-1], 'run_id=',d.get('run_id'),'native=',d.get('native_run_id'),'children=',len(d.get('child_returns',[])))
    except Exception as e: print(p,'ERR',e)
a='/home/boltzmann10/new_agent_scienece_env/antibody_design/task_011_il17a_igdesign_cdr_redesign/research/handoff_assembled.json'
import os
if os.path.exists(a):
    d=json.load(open(a)); print('assembled run_id=',d.get('run_id'),'children=',[c['worker'] for c in d.get('child_returns',[])])
