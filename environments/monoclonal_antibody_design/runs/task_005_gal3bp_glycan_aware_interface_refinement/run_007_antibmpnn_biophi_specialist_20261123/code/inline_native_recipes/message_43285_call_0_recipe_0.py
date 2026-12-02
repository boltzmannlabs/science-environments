import json, subprocess
from pathlib import Path
ROOT = Path("/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task5_subagent")
Ledger = "/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py"
Py = "/home/boltzmann10/anaconda3/bin/python"
def run(*a):
    r = subprocess.run([Py, Ledger, "--root", str(ROOT), *a], capture_output=True, text=True); return r.returncode, (r.stdout + r.stderr).strip()
rc, out = run("block", "--stage", "e-tc03-sasa-v3", "--reason", "v3 completed but its glycan atoms received radius 0 from freesasa (unknown resnames on colliding chain C numbering; warnings in attempt log), so BOTH dSASA endpoints are degenerate (global negative -3667 A^2 is a classifier artifact, and E1 dSASA=0 is trivially zero for radius-0 atoms). Outputs kept on disk; scientifically unusable for EP-ACC-02/03.")
print("block v3:", rc, out[:150])
rc, out = run("replace-stage", "--stage", "e-tc03-sasa-v3", "--file", str(ROOT/"execution/e-tc03-sasa-v4.json"), "--reason", "Diagnosis: radius-0 classifier artifact (above). Correction: glycan atoms on unique chain Z with element vdW radii (C 1.70/N 1.55/O 1.52 A), protein keeps freesasa defaults; global dSASA = protein-area difference; same convention string/sites/conformers/endpoints; outputs versioned to raw/tc03_v4/. Failed attempts preserved.")
print("replace v4:", rc, out[:200])
rc, out = run("schedule", "--max-local", "1", "--cpu", "2", "--ram-mb", "2048", "--gpu-lock", "/home/boltzmann10/MONOCLONAL_SUBAGENT/shared_gpu_stage.lock")
print("schedule:", rc, out[:300])