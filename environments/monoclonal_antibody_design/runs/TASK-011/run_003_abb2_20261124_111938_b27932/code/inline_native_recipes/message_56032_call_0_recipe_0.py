import json, subprocess
LEDGER='/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py'
R='/home/boltzmann10/new_agent_scienece_env/antibody_design/task_011_il17a_igdesign_cdr_redesign'
st=json.loads(subprocess.check_output(['python3',LEDGER,'--root',R,'status']).decode())
# Determine affected stages per finding by owner/worker + claim; use all active completed stage IDs as a safe disposition where relevant.
active=[s['id'] for s in st['stages'] if s['state']=='completed' and not s.get('superseded_by')]
print('active stages:', active)
# Print findings grouped for review of decision categories
for f in st['findings'][:3]:
    print(f['id'],'|',f.get('inputs',{}).get('payload',{}).get('claim','')[:150] if isinstance(f.get('inputs'),dict) else '')
