import sqlite3, json, os
# task7 ledger: worker coverage and returns
p="/home/boltzmann10/new_agent_scienece_env/antibody_design/task_007_huj3_gp120_fixed_framework_design/.execution/ledger.sqlite3"
db=sqlite3.connect(p)
print("=== task7 returns ===")
for r in db.execute("SELECT run_id,worker,phase FROM returns ORDER BY worker"):
    print("  ",r)
print("=== task7 meta task ===")
for r in db.execute("SELECT key,value FROM meta WHERE key='task'"):
    print(json.dumps(json.loads(r[1]),indent=1)[:900])
print("=== task7 review ===")
for r in db.execute("SELECT key,value FROM meta WHERE key='review'"):
    d=json.loads(r[1]); print("  worker",d.get("worker"),"phase",d.get("phase"),"run",d.get("run_id"),"verdict",d.get("verdict"))
db.close()
# WORKERS constant
import re
src=open("/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py").read()
m=re.search(r"^WORKERS\s*=.*",src,re.M)
print("\nWORKERS const:",m.group(0) if m else "not found")
