import json, subprocess, sqlite3
from pathlib import Path
ROOT = Path("/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task5_subagent")
Ledger = "/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py"
Py = "/home/boltzmann10/anaconda3/bin/python"
def run(*a):
    r = subprocess.run([Py, Ledger, "--root", str(ROOT), *a], capture_output=True, text=True); return r.returncode, (r.stdout + r.stderr).strip()
print(run("reconcile")[1][:200])
db = sqlite3.connect(str(ROOT/".execution/ledger.sqlite3"))
spec = json.loads(db.execute("SELECT spec FROM stages WHERE id='e-tc03-sasa-v3'").fetchone()[0]); db.close()
spec["id"] = "e-tc03-sasa-v4"
spec["outputs"] = [{"path":"raw/tc03_v4/summary.csv"}, {"path":"raw/tc03_v4/sasa_inventory.json"}]
spec["version"] = "s06 v4: glycan chain Z with element vdW radii classifier (freesasa default for protein); correct global dSASA convention (protein-area difference)"
(ROOT/"execution/e-tc03-sasa-v4.json").write_text(json.dumps(spec, indent=1))
t = (ROOT/"code/s06_sasa_glycan.py").read_text()
t = t.replace('OUT = os.path.join(ROOT, "raw", "tc03_v3")', 'OUT = os.path.join(ROOT, "raw", "tc03_v4")')
(ROOT/"code/s06_sasa_glycan.py").write_text(t)
rc, out = run("replace-stage", "--stage", "e-tc03-sasa-v3", "--file", str(ROOT/"execution/e-tc03-sasa-v4.json"), "--reason", "Diagnosis: v3 classified glycan atoms with unknown resnames on a colliding chain/residue numbering -> freesasa assigned radius 0 (warnings on disk) making the global dSASA negative and meaningless. Correction: glycan atoms written to a unique chain Z with a classifier giving element vdW radii (C 1.70/N 1.55/O 1.52 A); protein atoms keep freesasa defaults; global dSASA = protein-area difference between complex and complex+glycan. Same convention string, same sites/conformers/endpoints; outputs versioned to raw/tc03_v4/. First two attempts produced no usable scientific output (kept on disk).")
print("replace:", rc, out[:200])
rc, out = run("schedule", "--max-local", "1", "--cpu", "2", "--ram-mb", "2048", "--gpu-lock", "/home/boltzmann10/MONOCLONAL_SUBAGENT/shared_gpu_stage.lock")
print("schedule:", rc, out[:300])