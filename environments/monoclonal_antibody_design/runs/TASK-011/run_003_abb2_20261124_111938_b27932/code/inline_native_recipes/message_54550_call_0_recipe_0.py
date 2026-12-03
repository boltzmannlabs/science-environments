import json, hashlib
R='/home/boltzmann10/new_agent_scienece_env/antibody_design/task_011_il17a_igdesign_cdr_redesign'
def sha(p): return hashlib.sha256(open(p,'rb').read()).hexdigest()
P='/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime'
plan=json.load(open(R+'/.execution/plan.json'))
wf={w['id']:w['objective'] for w in plan['workflows']}
print(wf)
