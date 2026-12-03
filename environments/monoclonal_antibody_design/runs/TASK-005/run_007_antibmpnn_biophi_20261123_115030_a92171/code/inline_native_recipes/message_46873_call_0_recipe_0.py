import csv, json, subprocess, hashlib
from pathlib import Path
ROOT = Path("/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task5_subagent")
Ledger = "/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py"
Py = "/home/boltzmann10/anaconda3/bin/python"
def run(*a):
    r = subprocess.run([Py, Ledger, "--root", str(ROOT), *a], capture_output=True, text=True); return r.returncode, (r.stdout + r.stderr).strip()
def sha(rel): return hashlib.sha256((ROOT/rel).read_bytes()).hexdigest()
rows = list(csv.DictReader(open(ROOT/"raw/tc10/molprobity/candidate_summary.csv")))
print("cols:", list(rows[0].keys()))
for r in rows: print(r.get("candidate") or r.get("structure"), {k: r[k] for k in list(r)[:8]})
# record succeeded job (unknown -> succeeded is allowed? terminal receipt cannot regress from failed/succeeded; unknown -> succeeded is a forward transition)
print(run("record-job", "--stage", "e-tc10-qc", "--job-id", "6b05554a274b4c9537b25ec1", "--state", "succeeded")[1][:200])