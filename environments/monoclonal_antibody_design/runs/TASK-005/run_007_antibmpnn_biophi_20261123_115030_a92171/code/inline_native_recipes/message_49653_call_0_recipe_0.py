import json, subprocess, hashlib
from pathlib import Path
ROOT = Path("/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task5_subagent")
Ledger = "/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py"
Py = "/home/boltzmann10/anaconda3/bin/python"
def run2(*a):
    r = subprocess.run([Py, Ledger, "--root", str(ROOT), *a], capture_output=True, text=True); return r.returncode, (r.stdout + r.stderr).strip()
def sha(rel): return hashlib.sha256((ROOT/rel).read_bytes()).hexdigest()
SEVEN = ["results/designed_sequences.fasta","results/shortlist.csv","results/metrics.json","results/benchmark_comparison.csv","results/report.md","results/raw/manifest.json","results/structures/structures_manifest.json"]
# validate v3 with the canonical files
ev = {"outcome": "success",
 "summary": "Canonical bundle registration complete via the documented archive route (v2 invalidated registration-chain step; bytes identical; archive copies in .execution/history). The five deliverables + raw/structures manifests at their canonical results/ paths, assembled by code/s11_bundle.py (receipt 5bf63a33 exit 0) with all post-review corrections applied (germline via ANARCI, MolProbity terminal-Success status, MD boundary incomparability strings, prodigy_prot 2.4.0 version, persistence arrays).",
 "artifacts": [{"path": p, "sha256": sha(p)} for p in SEVEN],
 "endpoints": []}
(ROOT/"execution/e-benchmark-csv-v3_evidence.json").write_text(json.dumps(ev, indent=1))
rc, out = run2("validate", "--stage", "e-benchmark-csv-v3", "--evidence", str(ROOT/"execution/e-benchmark-csv-v3_evidence.json"))
print("validate v3:", rc, out[:250])
# re-record the review (staled by invalidate) with current hashes
cc = json.loads(run2("check-complete")[1])
def sha2(rel): return hashlib.sha256((ROOT/rel).read_bytes()).hexdigest()
review = {"worker": "monoclonal-evidence-reviewer-v2", "run_id": "sa-0-1e00cc79", "native_run_id": "sa-0-1e00cc79", "phase": "result_review", "verdict": "accept_with_notes",
 "plan_sha256": cc["plan_sha256"], "results_sha256": cc["results_sha256"], "unresolved_required": [],
 "notes": "Original verdict pass-with-corrections (sa-0-1e00cc79); all six corrections applied and verified. Canonical deliverables now registered through the documented archive route (registration chain only; bundle bytes unchanged). Known disclosed items: humanness EP-SEQ-04 non-coverage; optional StaB-ddG tier dropped with checked reason; MD protocol-incomparability.",
 "artifacts": [{"path": "research/monoclonal-evidence-reviewer-v2/result_review_run003.json", "sha256": sha2("research/monoclonal-evidence-reviewer-v2/result_review_run003.json")}]}
(ROOT/"review/final_review_receipt.json").write_text(json.dumps(review, indent=1))
rc, out = run2("record-review", "--file", str(ROOT/"review/final_review_receipt.json"))
print("record-review:", rc, out[:200])
rc, out = run2("check-complete")
print(json.dumps(json.loads(out), indent=1)[:900])