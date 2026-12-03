from sci_tools import terminal
import json
ROOT="/home/boltzmann10/new_agent_scienece_env/antibody_design/task_010_chimera_epitope_conditioned_cdr_design"
LED=f"python3 /home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py --root {ROOT}"
r = terminal(f"""
{LED} ready 2>&1 | head -5
echo '=== full specs for pending stages ==='
/home/boltzmann10/anaconda3/bin/python - <<'PY'
import sqlite3, json
db=sqlite3.connect('{ROOT}/.execution/ledger.sqlite3'); db.row_factory=sqlite3.Row
ids=['W1_S4_package','W2_S2_boltz2_prediction','W2_S3_convert_evaluate_v2','W2_S4_package','FINAL_package_and_benchmark_doc']
for i in ids:
    row=db.execute('SELECT spec,state FROM stages WHERE id=?',(i,)).fetchone()
    s=json.loads(row['spec'])
    print('===',i,'state',row['state'])
    print(' depends_on:',s.get('depends_on'))
    print(' inputs:',[{'path':x.get('path'),'from':x.get('from_stage')} for x in s.get('inputs',[])])
    print(' outputs:',[o['path'] for o in s.get('outputs',[])])
PY
""", timeout=30)
print(r["output"][:6000])
