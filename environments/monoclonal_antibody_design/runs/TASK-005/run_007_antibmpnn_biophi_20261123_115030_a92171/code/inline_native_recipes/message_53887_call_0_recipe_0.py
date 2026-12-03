import json, subprocess, hashlib
from pathlib import Path
ROOT = Path("/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task5_subagent")
Py = "/home/boltzmann10/anaconda3/bin/python"
Ledger = "/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py"
cc = json.loads(subprocess.run([Py, Ledger, "--root", str(ROOT), "check-complete"], capture_output=True, text=True).stdout)
print("check-complete:", json.dumps(cc))

# Verify the five required deliverables exist with sizes
for rel in ["results/designed_sequences.fasta","results/shortlist.csv","results/metrics.json","results/benchmark_comparison.csv","results/report.md"]:
    p = ROOT/rel
    print(f"{rel}: exists={p.exists()} bytes={p.stat().st_size if p.exists() else 0}")

# Verify independent result review artifact
rv = ROOT/"research/monoclonal-evidence-reviewer-v2/result_review_run003.json"
print("review artifact exists:", rv.exists())
if rv.exists():
    d = json.loads(rv.read_text())
    print("review verdict:", d.get("verdict"), "| unresolved_required:", d.get("unresolved_required"))
    print("review sha256:", hashlib.sha256(rv.read_bytes()).hexdigest())