import subprocess, json, time, hashlib, shutil
from pathlib import Path
ROOT = Path("/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task5_subagent")
Ledger = "/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py"
Py = "/home/boltzmann10/anaconda3/bin/python"
def run(*a):
    r = subprocess.run([Py, Ledger, "--root", str(ROOT), *a], capture_output=True, text=True); return r.returncode, (r.stdout + r.stderr).strip()
time.sleep(15)
print(run("reconcile")[1][:200])
# populate results/structures and results/raw (dir outputs - will need files for validation; instead replace with file manifest)
res = ROOT/"results"
(res/"structures").mkdir(exist_ok=True); (res/"raw").mkdir(exist_ok=True)
for arm in ["CTRL-REF","CTRL-MUT1","G3BP-F1-02","G3BP-F1-15","G3BP-F1-33","G3BP-F1-34","G3BP-F1-37"]:
    shutil.copy(ROOT/f"raw/arms/{arm}_complex.pdb", res/f"structures/{arm}_complex.pdb")
def sha(rel): return hashlib.sha256((ROOT/rel).read_bytes()).hexdigest()
inv = {"structures": {f.name: sha(f"results/structures/{f.name}") for f in sorted((res/"structures").glob("*.pdb"))},
       "raw_copies": {}}
(res/"raw/manifest.json").write_text(json.dumps(inv, indent=1))
print("structures copied:", len(inv["structures"]))