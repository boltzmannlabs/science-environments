import json, subprocess
from pathlib import Path
ROOT = Path("/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task5_subagent")
Py = "/home/boltzmann10/anaconda3/bin/python"
Ledger = "/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py"
st = json.loads(subprocess.run([Py, Ledger, "--root", str(ROOT), "status"], capture_output=True, text=True).stdout)

# final sanity: ledger complete, review recorded with fresh leaf, all 5 deliverables present
print("check-complete:", json.dumps(st['completion']))
print("recorded review native_run_id:", st['reviews'][0]['native_run_id'], "| verdict:", st['reviews'][0]['verdict'])
for rel in ["results/designed_sequences.fasta","results/shortlist.csv","results/metrics.json","results/benchmark_comparison.csv","results/report.md"]:
    p=ROOT/rel; print(f"  {rel}: {p.exists()} ({p.stat().st_size}B)")
print("fresh review artifact:", (ROOT/'research/monoclonal-evidence-reviewer-v2/result_review_run004_fresh.json').exists())
print("discrepancy note:", (ROOT/'raw/closure_discrepancy_20261125T0716Z.json').exists())