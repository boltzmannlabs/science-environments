from sci_tools import terminal
import json, sqlite3, hashlib
from pathlib import Path
ROOT=Path("/home/boltzmann10/new_agent_scienece_env/antibody_design/task_007_huj3_gp120_fixed_framework_design")
LEDGER="/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py"

r=terminal(f"python3 {LEDGER} --root {ROOT} check-complete")
print("CHECK-COMPLETE:", r["output"].strip())

st=ROOT/"STATE.md"
d=json.loads(st.read_text()) if st.exists() else {}
print("STATE status:", d.get("status"))
print("STATE do_not_repeat:", (d.get("do_not_repeat") or "")[:120])

RES=ROOT/"08_results/huj3_gp120_fixed_framework_design/run_001_huj3_cdr_fixed_framework_design"
def sha(p): return hashlib.sha256(Path(p).read_bytes()).hexdigest()
exp=d.get("verified_artifacts",{})
mism=[n for n,h in exp.items() if not (RES/n).exists() or sha(RES/n)!=h]
print("Bundle hash mismatches:", mism if mism else "NONE")

con=sqlite3.connect(f"{ROOT}/.execution/ledger.sqlite3")
print("Remote jobs:", list(con.execute("SELECT id,stage,state FROM jobs")) or "EMPTY")
con.close()
