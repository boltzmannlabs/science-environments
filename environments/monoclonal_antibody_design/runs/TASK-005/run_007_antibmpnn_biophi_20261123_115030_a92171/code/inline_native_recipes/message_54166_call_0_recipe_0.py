import json, subprocess
from pathlib import Path
ROOT = Path("/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task5_subagent")
Py = "/home/boltzmann10/anaconda3/bin/python"
Ledger = "/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py"
st = json.loads(subprocess.run([Py, Ledger, "--root", str(ROOT), "status"], capture_output=True, text=True).stdout)

# Last validated stage + its evidence/endpoints summary
final = max((s for s in st['stages'] if s.get('state')=='completed' and not s.get('superseded_by')), key=lambda s: float(s.get('updated',0)))
print("final validated stage:", final['id'], "updated:", final['updated'])
print("plan_sha:", st['plan_sha256'])
print("results_sha:", st['completion']['results_sha256'])

# Count endpoints and findings
eps = [e for sr in st['endpoint_results'] for e in sr.get('endpoints',[])]
print("total endpoint rows:", len(eps))
print("worker coverage:", st['worker_coverage'])

# size of key artifacts (for grant planning)
import os
for rel in ["results/metrics.json","results/benchmark_comparison.csv","results/shortlist.csv","results/report.md","results/designed_sequences.fasta",
            "research/monoclonal-evidence-reviewer-v2/result_review_run003.json"]:
    p=ROOT/rel
    print(f"  {rel}: {p.stat().st_size} bytes")