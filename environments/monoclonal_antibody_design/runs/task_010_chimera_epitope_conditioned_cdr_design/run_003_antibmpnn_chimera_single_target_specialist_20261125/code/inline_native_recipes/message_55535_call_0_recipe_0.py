from sci_tools import terminal
ROOT="/home/boltzmann10/new_agent_scienece_env/antibody_design/task_010_chimera_epitope_conditioned_cdr_design"
r = terminal(f"""
/home/boltzmann10/anaconda3/bin/python - <<'PY'
import sys, json, time
sys.path.insert(0,'/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime')
from ledger import Ledger
l=Ledger('{ROOT}')
t=l.get('task')
old=list(t['required_outputs'])
assert old==['chimera_cdr_results'], old
# Original task spec declares Directory: chimera_cdr_results/  -> directory deliverable
# requires trailing slash for the runtime's is_dir() completion branch.
with l.transaction():
    t['required_outputs']=['chimera_cdr_results/']
    l.put('task',t)
    l.event('required_output_registration_corrected', old=old, new=t['required_outputs'],
            reason='match original task spec Directory: chimera_cdr_results/ (directory, trailing slash); no science changed')
print('corrected required_outputs:', l.get('task')['required_outputs'])
PY
echo '=== check-complete ==='
python3 /home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py --root {ROOT} check-complete 2>&1 | /home/boltzmann10/anaconda3/bin/python -c "import json,sys;d=json.load(sys.stdin);print('complete',d['complete']);print('reasons',d['reasons'])"
""", timeout=30)
print(r["output"][:2000])
