import subprocess, json, os
TASK='/home/boltzmann10/new_agent_scienece_env/antibody_design/task_011_il17a_igdesign_cdr_redesign'
L=['python3','/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py','--root','.']
r=subprocess.run(L+['status'],capture_output=True,text=True,cwd=TASK)
d=json.loads(r.stdout)
print([(s['id'],s['state']) for s in d['stages']])
# inspect a stage's evidence/job state
r2=subprocess.run(L+['inspect','--stage','S_igdesign_hcdr3_gen'],capture_output=True,text=True,cwd=TASK)
print(r2.stdout[:800])