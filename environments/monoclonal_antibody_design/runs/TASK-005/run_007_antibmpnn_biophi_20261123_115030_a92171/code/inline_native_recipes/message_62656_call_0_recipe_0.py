import json, subprocess
from pathlib import Path
REC=Path("/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task5_subagent/benchmark_recovery_20261126T050919Z")
Py="/home/boltzmann10/anaconda3/bin/python"
Ledger="/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py"
# ledger status/inspect
for a in ("inspect","status"):
    r=subprocess.run([Py,Ledger,"--root",str(REC),a],capture_output=True,text=True)
    print(f"=== {a} rc={r.returncode} ==="); print(r.stdout[:2500]); print(r.stderr[:300])
# recovery assignment
print("=== RECOVERY_ASSIGNMENT.json ===")
print((REC/"RECOVERY_ASSIGNMENT.json").read_text()[:6000])
# monitor latest completion
ml=json.loads((REC/"monitor/latest.json").read_text())
print("\n=== monitor completion ===")
print(json.dumps(ml.get('completion'),indent=1))