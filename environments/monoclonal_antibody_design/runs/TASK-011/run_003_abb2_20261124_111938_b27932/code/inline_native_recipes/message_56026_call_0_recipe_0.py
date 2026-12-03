import json, subprocess
LEDGER='/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py'
R='/home/boltzmann10/new_agent_scienece_env/antibody_design/task_011_il17a_igdesign_cdr_redesign'
st=json.loads(subprocess.check_output(['python3',LEDGER,'--root',R,'status']).decode())
ids=[(f['id'],str(f.get('decision'))) for f in st['findings']]
print('findings:',len(ids),'undecided:',sum(1 for _,d in ids if d=='None'))
print('first 5:',ids[:5])
