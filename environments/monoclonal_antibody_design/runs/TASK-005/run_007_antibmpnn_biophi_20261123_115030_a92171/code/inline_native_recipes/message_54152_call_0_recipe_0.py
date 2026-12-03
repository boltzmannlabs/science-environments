import subprocess
from pathlib import Path
# scheduler reconcile source
arch = Path("/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime")
sched = arch/"scheduler.py"
if sched.exists():
    r = subprocess.run(["grep","-n","-E","def reconcile|returns|native_run_id|UPDATE returns|run_id",str(sched)], capture_output=True, text=True)
    print("=== scheduler reconcile refs ===")
    print(r.stdout[:4000])

# existing review artifact content (schema reference)
rv = Path("/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task5_subagent/research/monoclonal-evidence-reviewer-v2/result_review_run003.json")
import json
d=json.loads(rv.read_text())
print("\n=== existing review artifact top-level keys ===")
print(list(d.keys()))
print(json.dumps(d, indent=1)[:3500])