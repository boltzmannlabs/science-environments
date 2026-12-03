from sci_tools import terminal
RR="/home/boltzmann10/new_agent_scienece_env/antibody_design/task_010_chimera_epitope_conditioned_cdr_design/benchmark_recovery_20261126T050919Z"
r=terminal(f"""
/home/boltzmann10/anaconda3/bin/python - <<'PY'
import sqlite3,json
db=sqlite3.connect('{RR}/.execution/ledger.sqlite3');db.row_factory=sqlite3.Row
for k,v in db.execute('select key,value from meta'):
    print('===',k,'===')
    print(json.dumps(json.loads(v),indent=2)[:3000] if v else None)
print('stages:',[dict(r) for r in db.execute('select id,state from stages')])
print('returns:',[dict(r) for r in db.execute('select run_id,worker,phase from returns')])
print('events:',[dict(r) for r in db.execute('select kind,payload from events order by n desc limit 5')])
PY
""", timeout=30)
print(r["output"][:5000])
