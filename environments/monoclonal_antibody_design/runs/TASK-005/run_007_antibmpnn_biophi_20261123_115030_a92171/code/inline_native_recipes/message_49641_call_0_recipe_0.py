import json, subprocess, sqlite3, hashlib, shutil
from pathlib import Path
ROOT = Path("/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task5_subagent")
Ledger = "/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py"
Py = "/home/boltzmann10/anaconda3/bin/python"
def run2(*a):
    r = subprocess.run([Py, Ledger, "--root", str(ROOT), *a], capture_output=True, text=True); return r.returncode, (r.stdout + r.stderr).strip()
def sha(rel): return hashlib.sha256((ROOT/rel).read_bytes()).hexdigest()

SEVEN = ["results/designed_sequences.fasta","results/shortlist.csv","results/metrics.json","results/benchmark_comparison.csv","results/report.md","results/raw/manifest.json","results/structures/structures_manifest.json"]

# Step D: replace invalidated v2 with v3 declaring the CANONICAL paths (archive route)
db = sqlite3.connect(str(ROOT/".execution/ledger.sqlite3"))
spec = json.loads(db.execute("SELECT spec FROM stages WHERE id='e-benchmark-csv-v2'").fetchone()[0]); db.close()
v3 = json.loads(json.dumps(spec)); v3["id"] = "e-benchmark-csv-v3"
v3["outputs"] = [{"path": p} for p in SEVEN]
v3["version"] = "s11_bundle.py canonical registration (archive route from invalidated v2; bytes identical)"
(ROOT/"execution/e-benchmark-csv-v3.json").write_text(json.dumps(v3, indent=1))
rc, out = run2("replace-stage", "--stage", "e-benchmark-csv-v2", "--file", str(ROOT/"execution/e-benchmark-csv-v3.json"), "--reason", "Canonical registration of the same bundle bytes (v2 invalidated purely to enable the archive route; no scientific change; files at canonical paths already hashed in v2 evidence).", "--archive-overwritten-output")
print("replace->v3 (archive):", rc, out[:300])