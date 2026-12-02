import json, subprocess, hashlib
from pathlib import Path
ROOT = Path("/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task5_subagent")
Ledger = "/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py"
Py = "/home/boltzmann10/anaconda3/bin/python"
def run(*a):
    r = subprocess.run([Py, Ledger, "--root", str(ROOT), *a], capture_output=True, text=True); return r.returncode, (r.stdout + r_stderr(r)) if False else (r.returncode, (r.stdout + r.stderr).strip())
def r_stderr(r): return ""
def run2(*a):
    r = subprocess.run([Py, Ledger, "--root", str(ROOT), *a], capture_output=True, text=True); return r.returncode, (r.stdout + r.stderr).strip()
def sha(rel): return hashlib.sha256((ROOT/rel).read_bytes()).hexdigest()
# record the review
cc = run2("check-complete")
results_sha = json.loads(cc[1])["results_sha256"]
review = {"worker": "monoclonal-evidence-reviewer-v2", "run_id": "sa-0-1e00cc79", "native_run_id": "sa-0-1e00cc79", "phase": "result_review", "verdict": "pass-with-corrections",
 "plan_sha256": "a79c8cf9e26cb971e2009a164ce5434d8645ed503b43023a4361b638ef839ff3",
 "results_sha256": results_sha,
 "unresolved_required": [],
 "corrections": ["EVR-R003-001 germline identity computed via ANARCI 1.b (all 14 chains; IGHV1-69*02/IGKV3-15*01; V-identity 0.82-0.95) and embedded in metrics.json + report.md + environment metrics.csv", "EVR-R003-002 MolProbity status corrected to terminal Success with measured values", "EVR-R003-003 protocol-incomparability strings added to all 7 MD boundary rows", "EVR-R003-004 environment comparison.md H-bond column regenerated from canonical tc02_v2", "EVR-R003-005 prodigy version recorded (prodigy_prot 2.4.0 dist-info)", "EVR-R003-006 per-contact persistence arrays reconstructed from retained npz and recorded"],
 "artifacts": [{"path": "research/monoclonal-evidence-reviewer-v2/result_review_run003.json", "sha256": sha("research/monoclonal-evidence-reviewer-v2/result_review_run003.json")}]}
(ROOT/"review/final_review_receipt.json").parent.mkdir(exist_ok=True)
(ROOT/"review/final_review_receipt.json").write_text(json.dumps(review, indent=1))
rc, out = run2("record-review", "--file", str(ROOT/"review/final_review_receipt.json"))
print("record-review:", rc, out[:300])
rc, out = run2("check-complete")
print(json.dumps(json.loads(out), indent=1)[:1200])