import json, sqlite3
from pathlib import Path
ORIG=Path("/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task5_subagent")
REC=ORIG/"benchmark_recovery_20261126T050919Z"
db=sqlite3.connect(f"file:{REC}/.execution/ledger.sqlite3?mode=ro",uri=True); db.row_factory=sqlite3.Row
for r in db.execute("SELECT run_id,worker,phase,payload FROM returns ORDER BY run_id"):
    p=json.loads(r['payload']); print(r['run_id'],'|',r['worker'],'| phase',r['phase'],'| native_run_id',p.get('native_run_id'))
print('\nreview:',json.loads(db.execute("SELECT value FROM meta WHERE key='review'").fetchone()[0])['native_run_id'])
db.close()
# native delivered ids for these
home=Path('/home/boltzmann10/.sci')
ndb=sqlite3.connect(f'file:{home}/state.db?mode=ro',uri=True); ndb.row_factory=sqlite3.Row
# controller routes already delivered 27; check specific
import json as J
for rid in ['sa-0-2d884b90','sa-0-80ce0e15']:
    r=J.loads((home/'subagent-runs'/f'{rid}.json').read_text()); print(rid,'session',r['session_id'])
ndb.close()