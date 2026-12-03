import json, subprocess, sqlite3
from pathlib import Path
ROOT = Path("/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task5_subagent")
# Which path collides? Check all stage outputs for these paths
db = sqlite3.connect(str(ROOT/".execution/ledger.sqlite3"))
for sid, spec in db.execute("SELECT id, spec FROM stages"):
    outs = [o["path"] for o in json.loads(spec)["outputs"]]
    hits = [o for o in outs if o.startswith("results/")]
    if hits: print(sid, hits)
db.close()