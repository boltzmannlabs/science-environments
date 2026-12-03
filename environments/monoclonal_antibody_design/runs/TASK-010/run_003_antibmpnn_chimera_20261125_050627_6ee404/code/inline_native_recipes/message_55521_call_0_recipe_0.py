from sci_tools import terminal
import json
ROOT="/home/boltzmann10/new_agent_scienece_env/antibody_design/task_010_chimera_epitope_conditioned_cdr_design"
LED=f"python3 /home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py --root {ROOT}"
r = terminal(f"""
{LED} status 2>&1 | /home/boltzmann10/anaconda3/bin/python -c "
import json,sys;d=json.load(sys.stdin)
print('=== active stage states ===')
for s in d['stages']:
    if not s['superseded_by']: print(' ',s['id'],s['state'])
print('reviews:',[(r.get('worker'),r.get('run_id'),r.get('verdict')) for r in d['reviews']])
print('completion reasons:',d['completion']['reasons'])
"
echo '=== required_outputs registration ==='
/home/boltzmann10/anaconda3/bin/python -c "
import sqlite3,json;db=sqlite3.connect('{ROOT}/.execution/ledger.sqlite3');v=db.execute(\\\"select value from meta where key='task'\\\").fetchone()[0];print('required_outputs =',json.loads(v)['required_outputs'])"
echo '=== deliverable exists ==='; ls -la {ROOT}/chimera_cdr_results/
""", timeout=30)
print(r["output"][:4000])
