import json, sqlite3
from pathlib import Path
ROOT = Path("/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task5_subagent")

# 1) benchmark-analyst record: authentic native run ID
rec = ROOT/"research/monoclonal-benchmark-analyst/record.json"
d = json.loads(rec.read_text())
print("=== benchmark-analyst record.json top keys ===", list(d.keys()))
for k in ("upstream","native_run_id","subagent_run_id","run_id","worker","assignment_id","phase"):
    if k in d:
        print(f"  {k}:", json.dumps(d[k])[:600])

# 2) findings schema in ledger
dbp = ROOT/".execution/ledger.sqlite3"
con = sqlite3.connect(f"file:{dbp}?mode=ro", uri=True)
print("\n=== findings schema ===")
print(con.execute("SELECT sql FROM sqlite_master WHERE name='findings'").fetchone()[0])
print("=== returns schema ===")
print(con.execute("SELECT sql FROM sqlite_master WHERE name='returns'").fetchone()[0])
# benchmark-analyst findings ids currently in ledger
rows = con.execute("SELECT id,run_id FROM findings WHERE run_id='task5_subagent'").fetchall()
print("\nfindings under key task5_subagent:", [r[0] for r in rows])
con.close()