import json, hashlib, subprocess
ROOT='/home/boltzmann10/new_agent_scienece_env/antibody_design/task_015_il36r_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z'
p=ROOT+'/research/plan.json'; plan=json.load(open(p))
for s in plan['stages']:
    s['outputs']=[{'path':o} if isinstance(o,str) else o for o in s['outputs']]
open(p,'w').write(json.dumps(plan,indent=2)+'\n')
LED='/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py'
r=subprocess.run(['python3',LED,'--root',ROOT,'import-plan','--file',p],capture_output=True,text=True)
print('import-plan rc',r.returncode,(r.stdout+r.stderr)[:1200])
