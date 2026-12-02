from sci_tools import terminal
import json
ROOT="/home/boltzmann10/new_agent_scienece_env/antibody_design/task_010_chimera_epitope_conditioned_cdr_design"
r = terminal(f"""
/home/boltzmann10/anaconda3/bin/python - <<'PY'
import sqlite3,json,os
db=sqlite3.connect('{ROOT}/.execution/ledger.sqlite3');db.row_factory=sqlite3.Row
for i in ['W1_S4_package','W2_S3_convert_evaluate_v2','W2_S4_package','FINAL_package_and_benchmark_doc']:
    row=db.execute('SELECT spec,state FROM stages WHERE id=?',(i,)).fetchone()
    s=json.loads(row['spec'])
    cmd=s.get('command')
    script=None
    if cmd and len(cmd)>1: script=os.path.join('{ROOT}',cmd[1])
    print(i,'|state',row['state'],'|cmd',cmd,'|script_exists',os.path.exists(script) if script else 'n/a')
PY
""", timeout=30)
print(r["output"][:3000])
