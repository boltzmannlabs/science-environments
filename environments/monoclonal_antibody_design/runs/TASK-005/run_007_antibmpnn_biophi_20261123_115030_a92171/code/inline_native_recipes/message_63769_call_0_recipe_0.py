import json, sqlite3
from pathlib import Path
REC=Path("/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task5_subagent/benchmark_recovery_20261126T050919Z")
db=sqlite3.connect(f"file:{REC}/.execution/ledger.sqlite3?mode=ro",uri=True); db.row_factory=sqlite3.Row
rows=sorted([(r['id'],r['updated']) for r in db.execute("SELECT id,updated FROM stages WHERE state='completed' AND superseded_by IS NULL")],key=lambda x:x[1])
for sid,t in rows[-8:]: print(f"  {t:.2f} {sid}")
db.close()
# review started 1795672237.48; all scientific stages validated before it?
