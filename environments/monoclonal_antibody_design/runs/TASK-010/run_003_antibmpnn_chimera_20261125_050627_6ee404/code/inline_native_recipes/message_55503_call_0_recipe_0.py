from sci_tools import terminal
import json, sys
ROOT="/home/boltzmann10/new_agent_scienece_env/antibody_design/task_010_chimera_epitope_conditioned_cdr_design"
r = terminal(f"""
/home/boltzmann10/anaconda3/bin/python - <<'PY'
import sqlite3,json
db=sqlite3.connect('{ROOT}/.execution/ledger.sqlite3');db.row_factory=sqlite3.Row
print('tables:',[r[0] for r in db.execute(\"select name from sqlite_master where type='table'\")])
row=db.execute('select * from meta').fetchone()
print('meta keys:', dict(row).keys() if row else None)
PY
""", timeout=30)
print(r["output"][:2000])
