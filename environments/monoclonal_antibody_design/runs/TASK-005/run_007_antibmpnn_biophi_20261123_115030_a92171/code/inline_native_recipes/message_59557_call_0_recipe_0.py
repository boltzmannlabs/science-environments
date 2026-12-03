import json, sqlite3
from pathlib import Path
ROOT=Path("/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task5_subagent")
db=sqlite3.connect(f"file:{ROOT}/.execution/ledger.sqlite3?mode=ro",uri=True); db.row_factory=sqlite3.Row
for r in db.execute("SELECT run_id,worker,phase,payload,sha256 FROM returns ORDER BY run_id"):
    p=json.loads(r['payload'])
    print(r['run_id'],'|',r['worker'],'| native_run_id=',p.get('native_run_id'),'| run_id=',p.get('run_id'),'| sha=',r['sha256'][:16])
print("\nfindings run_id counts:")
for r in db.execute("SELECT run_id,count(*) c FROM findings GROUP BY run_id ORDER BY run_id"):
    print(" ",r['run_id'],r['c'])
print("\nrelevant events:")
for r in db.execute("SELECT kind,count(*) c FROM events WHERE kind LIKE '%return%' GROUP BY kind"):
    print(" ",r['kind'],r['c'])
db.close()