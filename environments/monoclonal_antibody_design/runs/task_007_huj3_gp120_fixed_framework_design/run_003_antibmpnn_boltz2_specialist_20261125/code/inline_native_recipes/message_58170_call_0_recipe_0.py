from sci_tools import terminal
import sqlite3, json
ROOT="/home/boltzmann10/new_agent_scienece_env/antibody_design/task_007_huj3_gp120_fixed_framework_design"
DB=f"{ROOT}/.execution/ledger.sqlite3"
con=sqlite3.connect(DB)
print("=== Ledger returns (authoritative research-return records) ===")
for rid,worker,phase,payload in con.execute("SELECT run_id,worker,phase,payload FROM returns ORDER BY worker"):
    p=json.loads(payload)
    print(f"  {worker:36} native_run_id={rid:14} phase={phase:12} run_id(payload)={p.get('run_id')} status={p.get('status')} findings={len(p.get('findings',[]))}")
print("\n=== Required workers vs returns ===")
task=json.loads(con.execute("SELECT value FROM meta WHERE key='task'").fetchone()[0])
req=set(task["required_workers"])
have={w for (w,) in con.execute("SELECT worker FROM returns WHERE phase IN ('research','preflight_review')")}
print("required:",sorted(req))
print("have    :",sorted(have))
print("MISSING :",sorted(req-have) or "NONE")
print("\n=== Findings resolved ===")
unres=list(con.execute("SELECT id,decision FROM findings WHERE decision IS NULL OR decision='clarification'"))
print("unresolved:",unres or "NONE", " total findings:",con.execute("SELECT count(*) FROM findings").fetchone()[0])
con.close()
