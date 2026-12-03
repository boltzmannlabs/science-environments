import json, hashlib, subprocess
from pathlib import Path
ROOT = Path("/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task5_subagent")
Ledger = "/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py"
Py = "/home/boltzmann10/anaconda3/bin/python"
plan = json.load(open(ROOT/"execution/plan.json")); eps = {e["id"]: e for e in plan["endpoints"]}
def sha(rel): return hashlib.sha256((ROOT/rel).read_bytes()).hexdigest()

ev = {"outcome": "success",
 "summary": "AntiBMPNN 40-candidate paired library adopted by scientific identity from terminal-Success platform job 6b001b888113790ff9a8b5d5 (identical input hash ref_rank1_clean.pdb 9c304752..., identical masks A:26-34,52-59,98-112; B:27-32,50-52,89-97, generation_count 40). Framework integrity re-asserted on all 40 candidates (0 non-CDR edits). Per-position reference-to-candidate mutation record written for VH and VL restricted to CDR windows. No duplicate submission.",
 "artifacts": [{"path": p, "sha256": sha(p)} for p in ["inputs/candidate_library.fasta", "inputs/candidate_mutation_record.csv", "raw/ga_reuse_provenance.json"]],
 "endpoints": [{"id": "EP-SEQ-02", "status": "computed", "value": 40, "definition": eps["EP-SEQ-02"]["definition"], "control_id": eps["EP-SEQ-02"]["control_id"], "evidence_path": "inputs/candidate_mutation_record.csv"}]}
(ROOT/"execution/ga-reuse-library_evidence.json").write_text(json.dumps(ev, indent=1))
r = subprocess.run([Py, Ledger, "--root", str(ROOT), "validate", "--stage", "ga-reuse-library", "--evidence", str(ROOT/"execution/ga-reuse-library_evidence.json")], capture_output=True, text=True)
print("ga-reuse-library:", r.returncode, r.stdout.strip()[:200], r.stderr.strip()[:200])

conv = json.load(open(ROOT/"inputs/glycan_convention.json"))
sites = {k: v.get("n_accepted") for k, v in conv["conformer_manifest"]["sites"].items()}
conf_files = sorted((ROOT/"inputs/glycan_conformers").glob("*.pdb"))
ev2 = {"outcome": "success",
 "summary": f"Frozen glycan conformer set at Man5GlcNAc2 scale (7KEW GlcNAc2-Man3 core + 2 ideal-geometry terminal mannoses) grafted onto the mature reference complex chain C at 7 N-glycosites (51/107/174/344/380/533/562); phi1 30-deg x phi2 45-deg grid, host-Asn linkage neighborhood exempt, >=2.5 A protein clearance; accepted per site {sites} ({len(conf_files)} conformer PDBs). Site 533 (FL N551) accepted 0 under the frozen rule (crowded; consistent with the s0 Man3 result 1/96) and is recorded as 0 conformers, not zero occlusion. Convention string frozen; identical set applied to all arms; never compared numerically to paper 2.9/~1299 A^2. ER-04 floor wording recorded (>=16.9 A heavy-atom).",
 "artifacts": [{"path": "inputs/glycan_convention.json", "sha256": sha("inputs/glycan_convention.json")}] + [{"path": f"inputs/glycan_conformers/{f.name}", "sha256": sha(f"inputs/glycan_conformers/{f.name}")} for f in conf_files],
 "endpoints": []}
(ROOT/"execution/p0-glycan_evidence.json").write_text(json.dumps(ev2, indent=1))
r = subprocess.run([Py, Ledger, "--root", str(ROOT), "validate", "--stage", "p0-glycan", "--evidence", str(ROOT/"execution/p0-glycan_evidence.json")], capture_output=True, text=True)
print("p0-glycan:", r.returncode, r.stdout.strip()[:200], r.stderr.strip()[:200])