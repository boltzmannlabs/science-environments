import sqlite3, json
db = sqlite3.connect("/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task5_subagent/.execution/ledger.sqlite3")
spec = json.loads(db.execute("SELECT spec FROM stages WHERE id='e-tc01-predict'").fetchone()[0])
print("original outputs:", [o["path"] for o in spec["outputs"]])
db.close()