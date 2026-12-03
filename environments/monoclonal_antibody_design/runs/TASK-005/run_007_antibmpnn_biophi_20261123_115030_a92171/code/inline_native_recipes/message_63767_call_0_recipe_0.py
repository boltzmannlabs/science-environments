import json, sqlite3, sys
from pathlib import Path
home=Path('/home/boltzmann10/.sci')
REC=Path("/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task5_subagent/benchmark_recovery_20261126T050919Z")
for rid in ['sa-0-80ce0e15','sa-0-2d884b90']:
    r=json.loads((home/'subagent-runs'/f'{rid}.json').read_text()); print(rid,'started',r.get('started_at'),'finished',r.get('finished_at'))
db=sqlite3.connect(f"file:{REC}/.execution/ledger.sqlite3?mode=ro",uri=True); db.row_factory=sqlite3.Row
rows=[r for r in db.execute("SELECT id,updated FROM stages WHERE state='completed' AND superseded_by IS NULL")]
mx=max(rows,key=lambda r:r['updated']); print("validated_at (max):",mx['id'],mx['updated'])
db.close()