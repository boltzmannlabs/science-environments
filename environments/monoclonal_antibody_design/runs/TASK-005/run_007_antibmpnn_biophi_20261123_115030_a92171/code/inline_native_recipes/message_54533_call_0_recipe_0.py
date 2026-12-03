import json, sqlite3, hashlib
from pathlib import Path
ROOT = Path("/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task5_subagent")
dbp = ROOT/".execution/ledger.sqlite3"
con = sqlite3.connect(f"file:{dbp}?mode=ro", uri=True)
row = con.execute("SELECT run_id,payload FROM returns WHERE run_id='task5_subagent'").fetchone()
p = json.loads(row[1])
print("stored payload keys:", list(p.keys()))
for k in ('schema_version','task_id','worker','phase','status','scientific_execution_performed','run_id','native_run_id'):
    print(f"  {k}:", p.get(k))
print("  artifacts:", json.dumps(p.get('artifacts'), indent=1)[:1500])
print("  n findings:", len(p.get('findings',[])))
con.close()
# verify artifact paths exist & hashes
for a in p.get('artifacts',[]):
    ap=ROOT/a['path']
    ok=ap.exists()
    h=hashlib.sha256(ap.read_bytes()).hexdigest() if ok else None
    print(f"  artifact {a['path']}: exists={ok} hash_match={h==a.get('sha256')}")