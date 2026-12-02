import json, subprocess
from pathlib import Path
ROOT = Path("/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task5_subagent")
Ledger = "/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py"
Py = "/home/boltzmann10/anaconda3/bin/python"
def run(*a):
    r = subprocess.run([Py, Ledger, "--root", str(ROOT), *a], capture_output=True, text=True); return r.returncode, (r.stdout + r.stderr).strip()
spec = json.loads((ROOT/"execution/e-tc04-md-v2.json").read_text())
spec["outputs"] = [{"path":"raw/tc04/md_run_log.json"}]   # original had 1 slot
(ROOT/"execution/e-tc04-md-v2.json").write_text(json.dumps(spec, indent=1))
rc, out = run("replace-stage", "--stage", "e-tc04-md", "--file", str(ROOT/"execution/e-tc04-md-v2.json"), "--reason", "Diagnosis: first attempt self-deadlocked (scheduler runner holds the shared GPU lock; in-script flock on the same file retried against its own holder; killed after 33 min, no scientific output). Fix: rely on the runner-held lock; in-script flock removed. Same frozen protocol/dependencies/endpoints; single slot = md_run_log.json (inventory as evidence).")
print("replace:", rc, out[:250])
rc, out = run("schedule", "--max-local", "1", "--cpu", "2", "--ram-mb", "4096", "--gpu-lock", "/home/boltzmann10/MONOCLONAL_SUBAGENT/shared_gpu_stage.lock")
print("schedule:", rc, out[:300])