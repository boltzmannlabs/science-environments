import json, sqlite3, hashlib
from pathlib import Path
home=Path("/home/boltzmann10/.sci")
ORIG=Path("/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task5_subagent")
REC=ORIG/"benchmark_recovery_20261126T050919Z"

# Persist the coordinator's verbatim consolidated message and the 4 leaf inline bodies
# Leaf bodies live in their own sessions' final assistant messages. Enumerate them.
db=sqlite3.connect(f"file:{home}/state.db?mode=ro",uri=True); db.row_factory=sqlite3.Row
leaves={'sa-0-3fd8e7f6':'antigen-researcher-v2','sa-0-7f876940':'antibody-tool-scout-v2',
        'sa-1-37705cfe':'monoclonal-benchmark-analyst','sa-0-c50ad710':'antibody-workflow-scientist-v2'}
native_dir=REC/"native_returns"; native_dir.mkdir(parents=True,exist_ok=True)
manifest=[]
for rid,w in leaves.items():
    r=json.loads((home/'subagent-runs'/f'{rid}.json').read_text())
    sid=r['session_id']
    # find last assistant content message with schema_version 2.0 and matching native_run_id/task
    found=None
    for (mid,content) in db.execute("SELECT id,content FROM messages WHERE session_id=? AND role='assistant' AND (tool_calls IS NULL OR tool_calls='[]') ORDER BY id DESC LIMIT 15",(sid,)):
        try: rec=json.loads(content or '')
        except Exception: continue
        if isinstance(rec,dict) and rec.get('schema_version')=='2.0' and rec.get('worker')==w:
            found=(mid,content,rec); break
    if found:
        mid,content,rec=found
        out=native_dir/f'{rid}.json'
        out.write_text(content)
        h=hashlib.sha256(content.encode()).hexdigest()
        manifest.append({'run_id':rid,'worker':w,'message_id':mid,'path':str(out.relative_to(REC)),
                         'sha256':h,'findings':len(rec.get('findings',[])),'task_id':rec.get('task_id')})
        print(f"{rid}: persisted msg {mid}, sha {h[:16]}, findings {len(rec.get('findings',[]))}, task {rec.get('task_id')}")
    else:
        print(rid,"NO VERBATIM RECORD FOUND")
# coordinator consolidated message
msgid=62552
content=db.execute("SELECT content FROM messages WHERE id=?",(msgid,)).fetchone()['content']
coord=REC/'native_returns/sa-0-622346b7_coordinator.json'; coord.write_text(content)
manifest.append({'run_id':'sa-0-622346b7','worker':'monoclonal-research-coordinator','message_id':msgid,
                 'path':str(coord.relative_to(REC)),'sha256':hashlib.sha256(content.encode()).hexdigest(),'kind':'consolidated'})
db.close()
mf=REC/'native_returns/manifest.json'; mf.write_text(json.dumps(manifest,indent=1))
print("manifest:",mf)
