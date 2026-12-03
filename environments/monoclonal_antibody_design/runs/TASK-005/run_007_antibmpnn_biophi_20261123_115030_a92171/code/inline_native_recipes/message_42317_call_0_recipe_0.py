import json, hashlib, subprocess
from pathlib import Path
ROOT = Path("/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task5_subagent")
Ledger = "/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py"
Py = "/home/boltzmann10/anaconda3/bin/python"
def run(*a):
    r = subprocess.run([Py, Ledger, "--root", str(ROOT), *a], capture_output=True, text=True); return r.returncode, (r.stdout + r.stderr).strip()
def sha(rel): return hashlib.sha256((ROOT/rel).read_bytes()).hexdigest()

# inventory file for slot 0
files = sorted((ROOT/"raw/arms").glob("*_complex.pdb"))
inv = {"protocol": "graft + PDBFixer addMissingAtoms(all residues) + addMissingHydrogens(7.0) + amber14 GBn2 OpenCL minimization 2000 steps; identical for all arms",
       "arms": {f.stem.replace("_complex",""): {"file": f.name, "sha256": hashlib.sha256(f.read_bytes()).hexdigest()} for f in files}}
(ROOT/"raw/arms/arms_inventory.json").write_text(json.dumps(inv, indent=1))

rc, out = run("block", "--stage", "e-build-arms", "--reason", "Frozen plan declared glob output raw/arms/*.pdb; ledger artifact verification is file-only so a glob cannot carry content-verified evidence. All 7 complexes were built and independently verified (0 framework edits, 0 severe clashes, E1 engaged, side chains complete); replacement declares an explicit arms inventory file + build_manifest.json with identical science, no regeneration.")
print("block:", rc, out[:200])

plan = json.load(open(ROOT/"execution/plan.json"))
old = next(s for s in plan["stages"] if s["id"] == "e-build-arms")
new = json.loads(json.dumps(old))
new["id"] = "e-build-arms-v2"
new["version"] = "s03_build_arms.py v1 + arms_inventory writer (evidence bundle)"
new["outputs"] = [{"path": "raw/arms/arms_inventory.json"}, {"path": "raw/arms/build_manifest.json"}]
(ROOT/"execution/e-build-arms-v2.json").write_text(json.dumps(new, indent=1))
rc, out = run("replace-stage", "--stage", "e-build-arms", "--file", str(ROOT/"execution/e-build-arms-v2.json"), "--reason", "Diagnosis: glob output cannot be content-verified (file-only artifact checks). Compatibility: same workflow/operation/dependencies/required endpoints, identical built complexes (already verified bytes on disk, no regeneration), slot-1 build_manifest.json path unchanged for all downstream consumers; slot-0 becomes an explicit per-arm inventory with hashes.")
print("replace-stage:", rc, out[:300])