from sci_tools import terminal
import sqlite3, json
DB="/home/boltzmann10/new_agent_scienece_env/antibody_design/task_007_huj3_gp120_fixed_framework_design/.execution/ledger.sqlite3"
con=sqlite3.connect(DB)
task=json.loads(con.execute("SELECT value FROM meta WHERE key='task'").fetchone()[0])
print(json.dumps(task, indent=2))
print("\n=== EVENTS (kind, at) ===")
for kind,at in con.execute("SELECT kind,at FROM events ORDER BY id"):
    print(f"  {kind} @ {at}")
con.close()
