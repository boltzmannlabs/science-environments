import sqlite3, json
db = sqlite3.connect("/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task5_subagent/.execution/ledger.sqlite3")
row = db.execute("SELECT spec FROM stages WHERE id='e-tc02-chem-v2'").fetchone()
spec = json.loads(row[0])
json.dump(spec, open("/tmp/tc02v2_spec.json","w"), indent=1)
print("outputs:", [o["path"] for o in spec["outputs"]], "| id:", spec["id"], "| kind:", spec["kind"])
