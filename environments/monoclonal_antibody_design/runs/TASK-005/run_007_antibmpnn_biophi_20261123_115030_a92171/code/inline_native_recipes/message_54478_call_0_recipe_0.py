import json, subprocess, hashlib
from pathlib import Path
ROOT = Path("/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task5_subagent")
Py = "/home/boltzmann10/anaconda3/bin/python"
Ledger = "/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py"

art_rel = "research/monoclonal-evidence-reviewer-v2/result_review_run004_fresh.json"
art = ROOT/art_rel
review = {
    "worker": "monoclonal-evidence-reviewer-v2",
    "run_id": "sa-0-fc81c814",
    "native_run_id": "sa-0-fc81c814",
    "phase": "result_review",
    "verdict": "accept_with_notes",
    "unresolved_required": [],
    "plan_sha256": "a79c8cf9e26cb971e2009a164ce5434d8645ed503b43023a4361b638ef839ff3",
    "results_sha256": "e8d4576b757af5d9ff6713f7b128c60912b98e087efe3582b907e2eb03efe346",
    "artifacts": [{"path": art_rel, "sha256": hashlib.sha256(art.read_bytes()).hexdigest()}],
    "notes": ("Fresh result review via antibody-specialist-v2 (sa-0-67ba912d) -> monoclonal-research-coordinator "
              "(sa-0-c5e708b8) -> monoclonal-evidence-reviewer-v2 leaf (sa-0-fc81c814), started 1795590478.4, "
              "after final stage validation e-benchmark-csv-v3 (1795535354.6). 7 findings R004-001..007; verdict "
              "accept_with_notes, unresolved_required=[]. Sole residual R004-007 is a documentation-only report.md "
              "germline-summary prose imprecision (metrics.json authoritative data correct); non-blocking. "
              "Independent MAIN verification: artifact sha256 recomputed and matched; native delivery + full parent "
              "chain confirmed against state.db; deliverables byte-identical to environment crosscheck package. "
              "Supersedes stale sa-0-1e00cc79 which predated final validation.")
}
payload = ROOT/"raw/review_run004_record.json"
payload.write_text(json.dumps(review, indent=1))
r = subprocess.run([Py, Ledger, "--root", str(ROOT), "record-review", "--file", str(payload)], capture_output=True, text=True)
print("returncode:", r.returncode)
print("stdout:", r.stdout)
print("stderr:", r.stderr)