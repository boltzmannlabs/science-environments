import json, sqlite3
from pathlib import Path
ORIG=Path("/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task5_subagent")
db=sqlite3.connect(f"file:{ORIG}/.execution/ledger.sqlite3?mode=ro",uri=True); db.row_factory=sqlite3.Row
for r in db.execute("SELECT run_id,worker,phase,payload FROM returns"):
    p=json.loads(r['payload']); print(r['worker'],"DB-phase",r['phase'],"payload-phase",p.get('phase'),"native",p.get('native_run_id'))
db.close()