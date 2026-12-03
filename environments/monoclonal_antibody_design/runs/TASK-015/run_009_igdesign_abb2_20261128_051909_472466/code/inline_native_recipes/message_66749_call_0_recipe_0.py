import json, os, hashlib
ROOT='/home/boltzmann10/new_agent_scienece_env/antibody_design/task_015_il36r_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z'
for fn in ['workflow_scientist_record.json','benchmark_analyst_record.json','evidence_reviewer_record.json']:
    d=json.load(open(ROOT+'/research/'+fn))
    print(fn,'artifacts=',json.dumps(d.get('artifacts'))[:1500])
