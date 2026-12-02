from sci_tools import terminal
RR="/home/boltzmann10/new_agent_scienece_env/antibody_design/task_010_chimera_epitope_conditioned_cdr_design/benchmark_recovery_20261126T050919Z"
r=terminal(f"""
/home/boltzmann10/anaconda3/bin/python - <<'PY'
import sqlite3,json,os
p='{RR}/.execution/ledger.sqlite3'
print('size',os.path.getsize(p))
db=sqlite3.connect(p);db.row_factory=sqlite3.Row
print('tables',[r[0] for r in db.execute(\"select name from sqlite_master where type='table'\")])
for k,v in db.execute('select key,value from meta'):
    print('meta',k,':',str(v)[:600])
for r in db.execute('select id,state from stages'): print('stage',dict(r))
PY
""", timeout=30)
print(r["output"][:3000])
