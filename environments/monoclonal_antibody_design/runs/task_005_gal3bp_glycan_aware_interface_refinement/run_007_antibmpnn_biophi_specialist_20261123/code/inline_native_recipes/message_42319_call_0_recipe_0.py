import json, subprocess
from pathlib import Path
ROOT = Path("/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task5_subagent")
Ledger = "/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py"
Py = "/home/boltzmann10/anaconda3/bin/python"
def run(*a):
    r = subprocess.run([Py, Ledger, "--root", str(ROOT), *a], capture_output=True, text=True); return r.returncode, (r.stdout + r.stderr).strip()
new = json.loads((ROOT/"execution/e-build-arms-v2.json").read_text())
new["outputs"] = [{"path": "raw/arms/arms_inventory.json"}, {"path": "raw/arms/build_manifest_v2.json"}]
(ROOT/"execution/e-build-arms-v2.json").write_text(json.dumps(new, indent=1))
# make s03 write build_manifest_v2.json too (and keep build_manifest.json for backward compat of already-run arms)
p = ROOT/"code/s03_build_arms.py"; t = p.read_text()
if "build_manifest_v2.json" not in t:
    t = t.replace('json.dump(manifest, open(os.path.join(OUT, "build_manifest.json"), "w"), indent=1)',
                  'json.dump(manifest, open(os.path.join(OUT, "build_manifest.json"), "w"), indent=1)\njson.dump(manifest, open(os.path.join(OUT, "build_manifest_v2.json"), "w"), indent=1)\ninv = {"protocol": manifest["protocol"], "arms": {a: {"file": m["file"], "sha256": __import__("hashlib").sha256(open(os.path.join(OUT, m["file"]), "rb").read()).hexdigest()} for a, m in manifest["arms"].items()}}\njson.dump(inv, open(os.path.join(OUT, "arms_inventory.json"), "w"), indent=1)')
    p.write_text(t)
import ast; ast.parse(t); print("s03 writes v2 manifest + inventory")
rc, out = run("replace-stage", "--stage", "e-build-arms", "--file", str(ROOT/"execution/e-build-arms-v2.json"), "--reason", "Diagnosis: glob output cannot be content-verified (file-only artifact checks). Compatibility: same workflow/operation/dependencies/required endpoints, identical built complexes; versioned manifest + inventory files; downstream slot-1 remapped by runtime to build_manifest_v2.json.")
print("replace-stage:", rc, out[:300])