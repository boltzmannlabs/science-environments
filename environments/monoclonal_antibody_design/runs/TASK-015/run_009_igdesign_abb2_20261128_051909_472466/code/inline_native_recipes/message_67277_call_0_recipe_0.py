import json, subprocess
ROOT='/home/boltzmann10/new_agent_scienece_env/antibody_design/task_015_il36r_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z'
LED='/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py'
plan=json.load(open(ROOT+'/research/plan.json'))
ep=next(e for e in plan['endpoints'] if e['id']=='E2_native_recovery')
ev=json.load(open(ROOT+'/research/W1_100_R1_evidence.json'))
ev['endpoints'][0]['definition']=ep['definition']; ev['endpoints'][0]['control_id']=ep['control_id']
open(ROOT+'/research/W1_100_R1_evidence.json','w').write(json.dumps(ev,indent=2))
r=subprocess.run(['python3',LED,'--root',ROOT,'validate','--stage','W1_100_R1','--evidence','research/W1_100_R1_evidence.json'],capture_output=True,text=True)
print('validate:',r.returncode,(r.stdout+r.stderr).strip())
