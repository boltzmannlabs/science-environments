import json, sqlite3, subprocess
from pathlib import Path
ROOT = Path("/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task5_subagent")
Py = "/home/boltzmann10/anaconda3/bin/python"
Ledger = "/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py"

dbp = ROOT/".execution/ledger.sqlite3"
con = sqlite3.connect(f"file:{dbp}?mode=ro", uri=True)
orig = {r[0]:(r[1],r[2],r[3]) for r in con.execute("SELECT id,decision,reason,stages FROM findings WHERE run_id='task5_subagent'")}
new = [r[0] for r in con.execute("SELECT id FROM findings WHERE id LIKE 'BA-%-nativekey'")]
con.close()
print("original BA decisions:")
for k,v in sorted(orig.items()): print(" ", k, "->", v)
print("new finding ids:", new)

# apply same decision/reason/stages to each -nativekey finding
for fid in new:
    base = fid[:-len('-nativekey')]
    decision, reason, stages = orig[base]
    stlist = json.loads(stages) if stages else []
    args=[Py, Ledger, "--root", str(ROOT), "decide", "--finding-id", fid,
          "--decision", decision, "--reason", (reason or '') + " [native-key linkage re-import sa-1-c4a5e0e0]",
          "--stages", ",".join(stlist)]
    r=subprocess.run(args, capture_output=True, text=True)
    print(f"decide {fid}: rc={r.returncode} {r.stdout.strip()[:120]} {r.stderr.strip()[:120]}")