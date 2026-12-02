import json, hashlib, subprocess
from pathlib import Path
ROOT = Path("/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task5_subagent")
Ledger = "/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py"
Py = "/home/boltzmann10/anaconda3/bin/python"
def run(*a):
    r = subprocess.run([Py, Ledger, "--root", str(ROOT), *a], capture_output=True, text=True); return r.returncode, (r.stdout + r.stderr).strip()

# make the script write a manifest file (version bump) so the replacement stage's declared file output is produced by the stage itself
p = ROOT/"code/s02_glycan_conformers.py"
t = p.read_text()
if "conformer_set_manifest.json" not in t:
    t = t.replace('''print(json.dumps({"sites": {k: v["n_accepted"] for k, v in manifest["sites"].items()}, "convention_file": os.path.join(ROOT, "inputs", "glycan_convention.json")}))''',
'''all_conf = sorted(f for f in os.listdir(OUTD) if f.endswith(".pdb"))
set_manifest = {"n_conformers": len(all_conf), "site_counts": {k: v["n_accepted"] for k, v in manifest["sites"].items()},
                "files": [{"file": f, "sha256": __import__("hashlib").sha256(open(os.path.join(OUTD, f), "rb").read()).hexdigest()} for f in all_conf],
                "convention_file_sha256": __import__("hashlib").sha256(open(os.path.join(ROOT, "inputs", "glycan_convention.json"), "rb").read()).hexdigest()}
json.dump(set_manifest, open(os.path.join(ROOT, "inputs", "conformer_set_manifest.json"), "w"), indent=1)
print(json.dumps({"sites": {k: v["n_accepted"] for k, v in manifest["sites"].items()}, "convention_file": os.path.join(ROOT, "inputs", "glycan_convention.json"), "set_manifest": os.path.join(ROOT, "inputs", "conformer_set_manifest.json")}))''')
    p.write_text(t)
print("script version bumped")

# preserve the conformer files as-is (deterministic; the replacement reruns the same builder and rewrites identical bytes)
rc, out = run("block", "--stage", "p0-glycan", "--reason", "Frozen plan declared a directory output (inputs/glycan_conformers/); ledger artifact verification is file-only so the directory cannot carry content-verified evidence. Conformers were generated (24 PDBs, 6 sites x 4; site 533 = 0) but the stage cannot be validated as declared. Replacement declares a file manifest (inputs/conformer_set_manifest.json) with identical science, same builder + manifest writer.")
print("block:", rc, out[:200])

plan = json.load(open(ROOT/"execution/plan.json"))
old = next(s for s in plan["stages"] if s["id"] == "p0-glycan")
new = json.loads(json.dumps(old))
new["id"] = "p0-glycan-v2"
new["version"] = "freesasa 2.2.1; s02_glycan_conformers.py v2 (adds conformer_set_manifest.json writer)"
new["outputs"] = [{"path": "inputs/glycan_convention.json"}, {"path": "inputs/conformer_set_manifest.json"}]
# downstream consumers referenced inputs/glycan_convention.json (slot 0) -> preserved; slot 1 remapped by runtime
(ROOT/"execution/p0-glycan-v2.json").write_text(json.dumps(new, indent=1))
rc, out = run("replace-stage", "--stage", "p0-glycan", "--file", str(ROOT/"execution/p0-glycan-v2.json"), "--reason", "Diagnosis: directory output cannot be content-verified (ledger file-only artifacts). Compatibility: same workflow/operation/dependencies/endpoints, same builder science (Man5GlcNAc2 scale, same grids/rules, identical conformer bytes), version bump adds a file manifest writer; downstream slot-0 path unchanged.")
print("replace-stage:", rc, out[:300])
rc, out = run("schedule", "--max-local", "2", "--cpu", "2", "--ram-mb", "2048", "--gpu-lock", "/home/boltzmann10/MONOCLONAL_SUBAGENT/shared_gpu_stage.lock")
print("schedule:", rc, out[:300])
import time; time.sleep(6)
rc, out = run("reconcile"); print("reconcile:", out[:200])
rc, out = run("status"); d = json.loads(out)
print([(s["id"], s["state"]) for s in d["stages"] if "glycan" in s["id"]])