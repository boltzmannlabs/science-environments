import csv, json, shutil, hashlib, subprocess
from pathlib import Path
ROOT = Path("/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task5_subagent")
Ledger = "/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py"
Py = "/home/boltzmann10/anaconda3/bin/python"
def run(*a):
    r = subprocess.run([Py, Ledger, "--root", str(ROOT), *a], capture_output=True, text=True); return r.returncode, (r.stdout + r.stderr).strip()
def sha(rel): return hashlib.sha256((ROOT/rel).read_bytes()).hexdigest()
shutil.copy("/home/boltzmann10/.sci/workspace/outputs/6b05536eb5ae2f156e63e6ae.csv", ROOT/"raw/seqq_v3/netsolp_results.csv")
rows = list(csv.reader(open(ROOT/"raw/seqq_v3/netsolp_results.csv")))
print("header:", rows[0]); print("n rows:", len(rows)-1); print("first:", rows[1]); print("last:", rows[-1])
# record job + validate stage (its declared outputs were raw/seqq/netsolp.csv - old path; needs replace)
db = __import__("sqlite3").connect(str(ROOT/".execution/ledger.sqlite3"))
spec = json.loads(db.execute("SELECT spec FROM stages WHERE id='e-netsolp'").fetchone()[0]); db.close()
print("netsolp declared outputs:", [o["path"] for o in spec["outputs"]])