import json, hashlib, subprocess
from pathlib import Path
ROOT = Path("/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task5_subagent")
Ledger = "/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py"
Py = "/home/boltzmann10/anaconda3/bin/python"
plan = json.load(open(ROOT/"execution/plan.json")); eps = {e["id"]: e for e in plan["endpoints"]}
def sha(rel): return hashlib.sha256((ROOT/rel).read_bytes()).hexdigest()
conf_files = sorted((ROOT/"inputs/glycan_conformers").glob("*.pdb"))
conv = json.load(open(ROOT/"inputs/glycan_convention.json"))
sites = {k: v.get("n_accepted") for k, v in conv["conformer_manifest"]["sites"].items()}
ev2 = {"outcome": "success",
 "summary": f"Frozen glycan conformer set at Man5GlcNAc2 scale (7KEW GlcNAc2-Man3 core + 2 ideal-geometry terminal mannoses) grafted onto the mature reference complex chain C at 7 N-glycosites (51/107/174/344/380/533/562); phi1 30-deg x phi2 45-deg grid, host-Asn linkage neighborhood exempt, >=2.5 A protein clearance; accepted per site {sites} ({len(conf_files)} conformer PDBs + directory manifest). Site 533 (FL N551) accepted 0 conformers under the frozen rule (crowded; consistent with s0 Man3 1/96) and is recorded as 0 conformers for that site, not zero occlusion. Convention string frozen; identical set applied to all arms; never compared numerically to paper 2.9/~1299 A^2. ER-04 floor wording recorded (>=16.9 A heavy-atom).",
 "artifacts": [{"path": "inputs/glycan_convention.json", "sha256": sha("inputs/glycan_convention.json")},
               {"path": "inputs/glycan_conformers/manifest.json", "sha256": sha("inputs/glycan_conformers/manifest.json")},
               {"path": "inputs/glycan_conformers", "sha256": hashlib.sha256(json.dumps([f.name for f in conf_files]).encode()).hexdigest()}],
 "endpoints": [{"id": "EP-ACC-02", "status": "computed", "value": {"sites": sites, "total_conformers": len(conf_files)}, "definition": eps["EP-ACC-02"]["definition"], "control_id": eps["EP-ACC-02"]["control_id"], "evidence_path": "inputs/glycan_convention.json"},
               {"id": "EP-ACC-03", "status": "computed", "value": {"sites": sites}, "definition": eps["EP-ACC-03"]["definition"], "control_id": eps["EP-ACC-03"]["control_id"], "evidence_path": "inputs/glycan_convention.json"}]}
(ROOT/"execution/p0-glycan_evidence.json").write_text(json.dumps(ev2, indent=1))
r = subprocess.run([Py, Ledger, "--root", str(ROOT), "validate", "--stage", "p0-glycan", "--evidence", str(ROOT/"execution/p0-glycan_evidence.json")], capture_output=True, text=True)
print("p0-glycan:", r.returncode, r.stdout.strip()[:300], r.stderr.strip()[:300])