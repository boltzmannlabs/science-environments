import json, hashlib, sqlite3
from pathlib import Path
ORIG=Path("/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task5_subagent")
REC=ORIG/"benchmark_recovery_20261126T050919Z"; RUN=REC/'run_001_antibmpnn_interface_refinement'
db=sqlite3.connect(f"file:{REC}/.execution/ledger.sqlite3?mode=ro",uri=True); db.row_factory=sqlite3.Row
# find which active stage evidence contains which artifacts
for r in db.execute("SELECT id,evidence FROM stages WHERE state='completed' AND superseded_by IS NULL"):
    ev=json.loads(r['evidence'] or '{}')
    arts=[a['path'] for a in ev.get('artifacts',[])]
    hit=[a for a in arts if any(k in a for k in ('metrics.json','shortlist.csv','benchmark_comparison.csv','report.md','designed_sequences.fasta'))]
    if hit: print(r['id'],'->',hit)
db.close()
print("\nrequired deliverables:")
for n in ['designed_sequences.fasta','metrics.json','shortlist.csv','benchmark_comparison.csv','report.md']:
    p=RUN/n; print(" ",n,p.exists(),hashlib.sha256(p.read_bytes()).hexdigest()[:12] if p.exists() else '')