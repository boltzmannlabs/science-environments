import json, subprocess, sqlite3, hashlib, shutil
from pathlib import Path
ROOT = Path("/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task5_subagent")
Ledger = "/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py"
Py = "/home/boltzmann10/anaconda3/bin/python"
def run2(*a):
    r = subprocess.run([Py, Ledger, "--root", str(ROOT), *a], capture_output=True, text=True); return r.returncode, (r.stdout + r.stderr).strip()
def sha(rel): return hashlib.sha256((ROOT/rel).read_bytes()).hexdigest()

SEVEN = ["results/designed_sequences.fasta","results/shortlist.csv","results/metrics.json","results/benchmark_comparison.csv","results/report.md","results/raw/manifest.json","results/structures/structures_manifest.json"]

# Step C: invalidate v2 (now completed) -> clears review, lets archive route run
rc, out = run2("invalidate", "--stage", "e-benchmark-csv-v2", "--reason", "Registration-chain step only (no scientific change): the versioned registration is invalidated so the canonical results/ paths can be registered through the documented archive route, closing the canonical-deliverable completion gap recorded in raw/ledger_edge_case_canonical_deliverables.json. Bundle bytes unchanged.")
print("invalidate v2:", rc, out[:300])