import json, hashlib, subprocess
from pathlib import Path
ROOT = Path("/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task5_subagent")
Ledger = "/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py"
Py = "/home/boltzmann10/anaconda3/bin/python"
def sha(rel): return hashlib.sha256((ROOT/rel).read_bytes()).hexdigest()
plan = json.load(open(ROOT/"execution/plan.json"))
eps = {e["id"]: e for e in plan["endpoints"]}

ev = {
 "outcome": "success",
 "summary": "Intake provenance frozen: task/benchmark/input hashes re-verified; numbering map (E1 paper-exact mature 202-281 verified 16/16 on chain C; FL=mature+18; 7 glycosites/sequons verified; VH58=L, VL91=Y for Mut1), controls (CTRL-REF/CTRL-MUT1/CTRL-S1/CTRL-MASK) and CDR masks written as the single authority for all downstream stages.",
 "artifacts": [{"path": p, "sha256": sha(p)} for p in ["inputs/intake_manifest.json", "inputs/numbering_map.json", "inputs/controls.json"]],
 "endpoints": [],
}
(ROOT/"execution/p0-intake_evidence.json").write_text(json.dumps(ev, indent=1))
r = subprocess.run([Py, Ledger, "--root", str(ROOT), "validate", "--stage", "p0-intake", "--evidence", str(ROOT/"execution/p0-intake_evidence.json")], capture_output=True, text=True)
print("p0-intake:", r.returncode, r.stdout.strip()[:300], r.stderr.strip()[:300])

ep_def = eps["EP-SEQ-02"]["definition"]
ev2 = {
 "outcome": "success",
 "summary": "AntiBMPNN 40-candidate paired library adopted by scientific identity from terminal-Success platform job 6b001b888113790ff9a8b5d5 (identical input hash ref_rank1_clean.pdb 9c304752..., identical masks A:26-34,52-59,98-112; B:27-32,50-52,89-97, generation_count 40). Framework integrity re-asserted on all 40 candidates (0 non-CDR edits). Per-position reference-to-candidate mutation record written for VH and VL restricted to CDR windows. No duplicate submission.",
 "artifacts": [{"path": p, "sha256": sha(p)} for p in ["inputs/candidate_library.fasta", "inputs/candidate_mutation_record.csv", "raw/ga_reuse_provenance.json"]],
 "endpoints": [{"id": "EP-SEQ-02", "status": "computed", "value": 40, "definition": ep_def, "control_id": eps["EP-SEQ-02"]["control_id"], "evidence_path": "inputs/candidate_mutation_record.csv"}],
}
(ROOT/"execution/ga-reuse-library_evidence.json").write_text(json.dumps(ev2, indent=1))
r = subprocess.run([Py, Ledger, "--root", str(ROOT), "validate", "--stage", "ga-reuse-library", "--evidence", str(ROOT/"execution/ga-reuse-library_evidence.json")], capture_output=True, text=True)
print("ga-reuse-library:", r.returncode, r.stdout.strip()[:300], r.stderr.strip()[:300])