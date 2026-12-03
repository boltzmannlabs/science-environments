import json, subprocess
ROOT = "/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task5_subagent"
Ledger = "/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py"
Py = "/home/boltzmann10/anaconda3/bin/python"
def run(*a):
    r = subprocess.run([Py, Ledger, "--root", ROOT, *a], capture_output=True, text=True); return r.returncode, (r.stdout + r.stderr).strip()
import sqlite3
db = sqlite3.connect(ROOT+"/.execution/ledger.sqlite3")
spec = json.loads(db.execute("SELECT spec FROM stages WHERE id='e-tc04-md'").fetchone()[0]); db.close()
spec["id"] = "e-tc04-md-v2"
spec["outputs"] = [{"path":"raw/tc04/md_run_log.json"}, {"path":"raw/tc04/md_inventory.json"}]
spec["version"] = "s08_md.py v2 (self-deadlock fix: scheduler runner holds the shared GPU lock; no in-script flock)"
(ROOT+"/execution/e-tc04-md-v2.json").write_text(json.dumps(spec, indent=1))
rc, out = run("replace-stage", "--stage", "e-tc04-md", "--file", ROOT+"/execution/e-tc04-md-v2.json", "--reason", "Diagnosis: first attempt self-deadlocked - the scheduler runner already holds the shared exclusive GPU lock (inherited --gpu-fd), and the script additionally flocked the same file, retrying forever against its own holder (killed after 33 min of retries; no scientific output). Fix: use the runner-held lock, drop the in-script flock. Same frozen protocol/dependencies/endpoints; versioned outputs md_run_log.json + md_inventory.json.")
print("replace:", rc, out[:250])
rc, out = run("schedule", "--max-local", "1", "--cpu", "2", "--ram-mb", "4096", "--gpu-lock", "/home/boltzmann10/MONOCLONAL_SUBAGENT/shared_gpu_stage.lock")
print("schedule:", rc, out[:300])