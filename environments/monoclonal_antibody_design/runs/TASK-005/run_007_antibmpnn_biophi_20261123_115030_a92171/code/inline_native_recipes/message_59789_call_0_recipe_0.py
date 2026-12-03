import json, sqlite3, hashlib
from pathlib import Path
ROOT=Path("/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task5_subagent")
db=sqlite3.connect(f"file:{ROOT}/.execution/ledger.sqlite3?mode=ro",uri=True); db.row_factory=sqlite3.Row
for key in ('task5_subagent','sa-1-c4a5e0e0'):
    r=db.execute("SELECT payload FROM returns WHERE run_id=?",(key,)).fetchone()
    p=json.loads(r['payload'])
    print("="*60); print("KEY:",key)
    print("  run_id:",p.get('run_id'),"native_run_id:",p.get('native_run_id'))
    print("  worker:",p.get('worker'),"phase:",p.get('phase'),"status:",p.get('status'))
    print("  artifacts:",json.dumps(p.get('artifacts'),indent=1))
    print("  n findings:",len(p.get('findings',[])),"ids:",[f['finding_id'] for f in p.get('findings',[])][:10])
db.close()

# The canonical native record: what artifacts does the real consumed return carry?
home=Path("/home/boltzmann10/.sci")
run=json.loads((home/"subagent-runs/sa-1-c4a5e0e0.json").read_text())
ndb=sqlite3.connect(f"file:{home}/state.db?mode=ro",uri=True)
for (raw,) in ndb.execute("SELECT content FROM messages WHERE session_id=? AND role='assistant' AND (tool_calls IS NULL OR tool_calls='[]') ORDER BY id DESC LIMIT 30",(run['session_id'],)):
    try: rec=json.loads(raw or '')
    except Exception: continue
    if rec.get('native_run_id')=='sa-1-c4a5e0e0':
        print("\nNATIVE record artifacts:",json.dumps(rec.get('artifacts'),indent=1))
        print("native findings count:",len(rec.get('findings',[])))
        break
ndb.close()