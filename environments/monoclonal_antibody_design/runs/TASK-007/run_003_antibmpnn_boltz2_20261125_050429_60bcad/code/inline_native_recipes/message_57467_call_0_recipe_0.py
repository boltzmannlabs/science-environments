from sci_tools import terminal, read_file
import json, hashlib
from pathlib import Path
ROOT=Path("/home/boltzmann10/new_agent_scienece_env/antibody_design/task_007_huj3_gp120_fixed_framework_design")
LEDGER="/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py"

# 1. Ledger completion check (authoritative)
r=terminal(f"python3 {LEDGER} --root {ROOT} check-complete")
print("CHECK-COMPLETE:", r["output"].strip())

# 2. STATE.md terminal status
st=ROOT/"STATE.md"
print("\nSTATE.md exists:", st.exists())
if st.exists():
    d=json.loads(st.read_text())
    print("STATE status:", d.get("status"))
    print("STATE check-complete:", d.get("ledger_check_complete"))
    print("STATE final_review verdict:", d.get("final_review",{}).get("verdict"))
    print("STATE do_not_repeat:", d.get("do_not_repeat"))

# 3. Bundle artifacts still present and hashes match STATE
def sha(p): return hashlib.sha256(Path(p).read_bytes()).hexdigest()
RES=ROOT/"08_results/huj3_gp120_fixed_framework_design/run_001_huj3_cdr_fixed_framework_design"
print("\nBundle files present:", sorted(f.name for f in RES.iterdir() if f.is_file()))
if st.exists():
    expected=json.loads(st.read_text()).get("verified_artifacts",{})
    mism=[n for n,h in expected.items() if not (RES/n).exists() or sha(RES/n)!=h]
    print("Artifact hash mismatches vs STATE.md:", mism if mism else "NONE")

# 4. No pending/local jobs
r2=terminal(f"python3 {LEDGER} --root {ROOT} status")
d2=json.loads(r2["output"])
print("\nStages:", [(s.get("id"),s.get("state")) for s in d2.get("stages",[])] if isinstance(d2.get("stages"),list) else d2.get("stages"))
print("Reviews recorded:", len(d2.get("reviews",[])))
