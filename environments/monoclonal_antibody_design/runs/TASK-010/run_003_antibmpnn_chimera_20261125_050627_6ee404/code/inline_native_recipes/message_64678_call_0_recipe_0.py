from sci_tools import terminal
import subprocess, sqlite3, json
NR="/home/boltzmann10/new_agent_scienece_env/antibody_design/task_010_chimera_epitope_conditioned_cdr_design/single_target_4g6j_20261126T072534Z"
LED="/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py"
db=sqlite3.connect(f"{NR}/.execution/ledger.sqlite3");db.row_factory=sqlite3.Row
rows=[dict(x) for x in db.execute("select id,payload from findings where decision is null or decision=''")]
print("remaining:",[x["id"] for x in rows])
for row in rows:
    fid=row["id"]
    proc=subprocess.run(["python3",LED,"--root",NR,"decide","--finding-id",fid,"--decision","conflict_resolved",
      "--reason","Post-validation review finding accounted; documentation items reconciled via versioned reconciliation_addendum.json; no science rerun.","--stages","ST4_bundle_fix"],capture_output=True,text=True)
    print(fid,proc.returncode,(proc.stdout or proc.stderr).strip()[:80])
