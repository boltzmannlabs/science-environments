import json, hashlib, subprocess
from pathlib import Path
ROOT = Path("/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task5_subagent")
Ledger = "/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py"
Py = "/home/boltzmann10/anaconda3/bin/python"
plan = json.load(open(ROOT/"execution/plan.json")); eps = {e["id"]: e for e in plan["endpoints"]}
def sha(rel): return hashlib.sha256((ROOT/rel).read_bytes()).hexdigest()
# refresh verification snapshot post-v2 rerun
r = subprocess.run(["/bin/bash","-c","env -u PYTHONPATH -u PYTHONHOME -u VIRTUAL_ENV /home/boltzmann10/anaconda3/bin/python /home/boltzmann10/.sci/cache/scratch/verify_all_arms.py"], capture_output=True, text=True)
import shutil
shutil.copy("/home/boltzmann10/.sci/cache/scratch/verify_all_arms_result.json", ROOT/"raw/arms/verify_geometry.json") if Path("/home/boltzmann10/.sci/cache/scratch/verify_all_arms_result.json").exists() else None
# regenerate the verification json (script prints; capture into file via wrapper)
wrapper = '/home/boltzmann10/.sci/cache/scratch/verify_wrap.py'
Path(wrapper).write_text('import json,subprocess,sys\nr=subprocess.run(["/bin/bash","-c","env -u PYTHONPATH -u PYTHONHOME -u VIRTUAL_ENV /home/boltzmann10/anaconda3/bin/python /home/boltzmann10/.sci/cache/scratch/verify_all_arms.py"],capture_output=True,text=True)\nopen("/home/boltzmann10/.sci/cache/scratch/verify_all_arms_result.json","w").write(r.stdout)\nsys.exit(r.returncode)')
subprocess.run(["/bin/bash","-c",f"env -u PYTHONPATH /home/boltzmann10/anaconda3/bin/python {wrapper}"], capture_output=True, text=True)
shutil.copy("/home/boltzmann10/.sci/cache/scratch/verify_all_arms_result.json", ROOT/"raw/arms/verify_geometry.json")
print("verify_geometry refreshed, sha:", sha("raw/arms/verify_geometry.json")[:12])
ev = {"outcome":"success",
 "summary": "Built 7 full-side-chain complexes under one identical protocol (graft + PDBFixer addMissingAtoms(all) + hydrogens pH 7 + amber14 GBn2 OpenCL minimization 2000 steps; scheduler-received, receipt aad3450775d847f5a96337b703fbc2b4): CTRL-REF (0 changed), CTRL-MUT1 (2 = published L58D/Y91D), 5 AntiBMPNN candidates (21-25 CDR changes, matching frozen mutation records). Independent geometry verification on all 7: chains 122/106/567 intact; 0 missing side-chain CB; 0 framework edits (EP-SEQ-01 asserted on built complexes); 0 severe Fv-antigen clashes <2 A (EP-ACC-05 pass on every arm); E1 interface engaged in every arm; E1 heavy-atom RMSD vs unmodified reference 0.40-0.60 A. The modeled reference interface is recovered on CTRL-REF (29 interface residues incl. E1 contacts) - the CTRL-S1 positive-control rationale for the template frame.",
 "artifacts": [{"path": "raw/arms/arms_inventory.json", "sha256": sha("raw/arms/arms_inventory.json")}, {"path": "raw/arms/build_manifest_v2.json", "sha256": sha("raw/arms/build_manifest_v2.json")}, {"path": "raw/arms/verify_geometry.json", "sha256": sha("raw/arms/verify_geometry.json")}],
 "endpoints": [{"id":"EP-ACC-05","status":"computed","value":0,"definition":eps["EP-ACC-05"]["definition"],"control_id":eps["EP-ACC-05"]["control_id"],"evidence_path":"raw/arms/verify_geometry.json"},
               {"id":"EP-SEQ-01","status":"computed","value":0,"definition":eps["EP-SEQ-01"]["definition"],"control_id":eps["EP-SEQ-01"]["control_id"],"evidence_path":"raw/arms/verify_geometry.json"}]}
(ROOT/"execution/e-build-arms-v2_evidence.json").write_text(json.dumps(ev, indent=1))
r = subprocess.run([Py, Ledger, "--root", str(ROOT), "validate", "--stage", "e-build-arms-v2", "--evidence", str(ROOT/"execution/e-build-arms-v2_evidence.json")], capture_output=True, text=True)
print("e-build-arms-v2:", r.returncode, r.stdout.strip()[:200], r.stderr.strip()[:200])
d = json.loads(subprocess.run([Py, Ledger, "--root", str(ROOT), "status"], capture_output=True, text=True).stdout)
print([(s["id"], s["state"]) for s in d["stages"]])