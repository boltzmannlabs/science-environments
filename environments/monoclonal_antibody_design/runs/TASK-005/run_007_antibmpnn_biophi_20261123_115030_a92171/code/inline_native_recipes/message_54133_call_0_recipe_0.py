import json, subprocess, sqlite3, hashlib
from pathlib import Path
ROOT = Path("/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task5_subagent")
Py = "/home/boltzmann10/anaconda3/bin/python"
Ledger = "/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py"

# Raw benchmark-analyst return payload (read-only) - does it carry findings / native_run_id?
dbp = ROOT/".execution/ledger.sqlite3"
con = sqlite3.connect(f"file:{dbp}?mode=ro", uri=True)
rows = con.execute("SELECT run_id,payload FROM returns ORDER BY run_id").fetchall()
print("=== returns rows (key | worker | phase | native_run_id in payload? | #findings) ===")
for key,pay in rows:
    p=json.loads(pay)
    print(f"  key={key!r} worker={p.get('worker')} phase={p.get('phase')} payload.run_id={p.get('run_id')!r} payload.native_run_id={p.get('native_run_id')!r} findings={len(p.get('findings',[]))}")
con.close()

# Independent sha256 of frozen deliverables and review artifact
print("\n=== independent sha256 of deliverables ===")
for rel in ["results/designed_sequences.fasta","results/shortlist.csv","results/metrics.json","results/benchmark_comparison.csv","results/report.md"]:
    p=ROOT/rel
    print(f"  {rel}: {hashlib.sha256(p.read_bytes()).hexdigest()}")

# Review artifact hash
rv=ROOT/"research/monoclonal-evidence-reviewer-v2/result_review_run003.json"
print("\n  review artifact sha256:", hashlib.sha256(rv.read_bytes()).hexdigest())

# Research record dirs (authentic IDs for context)
print("\n=== research record files ===")
for d in sorted((ROOT/"research").iterdir()) if (ROOT/"research").exists() else []:
    if d.is_dir():
        fs=list(d.glob("*.json"))+list(d.glob("*.md"))
        print(f"  {d.name}: {[f.name for f in fs][:8]}")