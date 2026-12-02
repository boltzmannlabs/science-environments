import json, sqlite3, hashlib
from pathlib import Path
home=Path("/home/boltzmann10/.sci")
ROOT=Path("/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task5_subagent")

run=json.loads((home/"subagent-runs/sa-1-c4a5e0e0.json").read_text())
print("run_id:",run['run_id'],"| specialist:",run.get('specialist'),"| status:",run.get('status'))
print("session_id:",run.get('session_id'),"| parent_run_id:",run.get('parent_run_id'),"| parent_session_id:",run.get('parent_session_id'))

db=sqlite3.connect(f"file:{home}/state.db?mode=ro",uri=True); db.row_factory=sqlite3.Row
# consumed delegate_task envelope in parent session
psid=run['parent_session_id']
found=[]
for (content,) in db.execute("SELECT content FROM messages WHERE session_id=? AND role='tool' AND tool_name='delegate_task'",(psid,)):
    try: env=json.JSONDecoder().raw_decode((content or '').lstrip())[0]
    except Exception: continue
    for item in env.get('results',[]) or []:
        if isinstance(item,dict) and item.get('run_id')=='sa-1-c4a5e0e0':
            found.append({k:item.get(k) for k in ('run_id','status','specialist','schema_valid')})
print("consumed envelopes:",found)

# full record in leaf session with task_id + artifacts
for (raw,) in db.execute("SELECT content FROM messages WHERE session_id=? AND role='assistant' AND (tool_calls IS NULL OR tool_calls='[]') ORDER BY id DESC LIMIT 20",(run['session_id'],)):
    try: rec=json.loads(raw or '')
    except Exception: continue
    if rec.get('native_run_id')=='sa-1-c4a5e0e0' or (rec.get('worker')=='monoclonal-benchmark-analyst' and rec.get('schema_version')=='2.0'):
        print("record task_id:",rec.get('task_id'),"| worker:",rec.get('worker'),"| phase:",rec.get('phase'),"| status:",rec.get('status'))
        for a in rec.get('artifacts',[]):
            ap=Path(a['path']); ok=ap.exists() and hashlib.sha256(ap.read_bytes()).hexdigest()==a.get('sha256')
            print("  artifact:",ap.name,"verified:",ok)
        break
db.close()

# current stale row payload comparison with canonical handoff record
ledgerdb=sqlite3.connect(f"file:{ROOT}/.execution/ledger.sqlite3?mode=ro",uri=True)
row=ledgerdb.execute("SELECT payload FROM returns WHERE run_id='task5_subagent'").fetchone()
p=json.loads(row[0]); print("\nstale row payload task_id:",p.get('task_id'),"worker:",p.get('worker'),"findings:",len(p.get('findings',[])))
ledgerdb.close()