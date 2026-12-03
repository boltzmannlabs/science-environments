import sqlite3, json
db = sqlite3.connect("/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task5_subagent/.execution/ledger.sqlite3")
for sid in ('e-tc04-md','e-md-shortlist-gate','e-md-analysis'):
    spec = json.loads(db.execute("SELECT spec FROM stages WHERE id=?",(sid,)).fetchone()[0])
    print(sid, "| kind:", spec["kind"], "| cmd:", spec.get("command"), "| outputs:", [o["path"] for o in spec["outputs"]], "| deps:", spec["depends_on"])
db.close()