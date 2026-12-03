import json, hashlib, subprocess
from pathlib import Path
ROOT = Path("/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task5_subagent")
Ledger = "/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py"
Py = "/home/boltzmann10/anaconda3/bin/python"
def run(*a):
    r = subprocess.run([Py, Ledger, "--root", str(ROOT), *a], capture_output=True, text=True); return r.returncode, (r.stdout + r.stderr).strip()

p = ROOT/"code/s02_glycan_conformers.py"
t = p.read_text()
t = t.replace('json.dump(conv, open(os.path.join(ROOT, "inputs", "glycan_convention.json"), "w"), indent=1)',
              'json.dump(conv, open(os.path.join(ROOT, "inputs", "glycan_convention_v2.json"), "w"), indent=1)')
t = t.replace('"convention_file": os.path.join(ROOT, "inputs", "glycan_convention.json")',
              '"convention_file": os.path.join(ROOT, "inputs", "glycan_convention_v2.json")')
t = t.replace('"convention_file_sha256": __import__("hashlib").sha256(open(os.path.join(ROOT, "inputs", "glycan_convention.json"), "rb").read()).hexdigest()}',
              '"convention_file_sha256": __import__("hashlib").sha256(open(os.path.join(ROOT, "inputs", "glycan_convention_v2.json"), "rb").read()).hexdigest()}')
p.write_text(t)
print("script now writes versioned convention file")

new = json.loads((ROOT/"execution/p0-glycan-v2.json").read_text())
new["outputs"] = [{"path": "inputs/glycan_convention_v2.json"}, {"path": "inputs/conformer_set_manifest.json"}]
(ROOT/"execution/p0-glycan-v2.json").write_text(json.dumps(new, indent=1))
rc, out = run("replace-stage", "--stage", "p0-glycan", "--file", str(ROOT/"execution/p0-glycan-v2.json"), "--reason", "Diagnosis: directory output cannot be content-verified (ledger file-only artifacts). Compatibility: same workflow/operation/dependencies/endpoints, same builder science (Man5GlcNAc2 scale, same grids/rules; conformer PDB bytes identical), version bump writes a versioned convention file + set manifest; downstream e-tc03-sasa slot remapped by the runtime.")
print("replace-stage:", rc, out[:400])
if rc == 0:
    rc, out = run("schedule", "--max-local", "2", "--cpu", "2", "--ram-mb", "2048", "--gpu-lock", "/home/boltzmann10/MONOCLONAL_SUBAGENT/shared_gpu_stage.lock")
    print("schedule:", rc, out[:300])
    import time; time.sleep(6)
    rc, out = run("reconcile"); print("reconcile:", out[:300])
    rc, out = run("status"); d = json.loads(out)
    print([(s["id"], s["state"]) for s in d["stages"] if "glycan" in s["id"]])