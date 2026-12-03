import json, sqlite3, hashlib
from pathlib import Path
home=Path("/home/boltzmann10/.sci")
REC=Path("/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task5_subagent/benchmark_recovery_20261126T050919Z")
# verify native chain
db=sqlite3.connect(f"file:{home}/state.db?mode=ro",uri=True); db.row_factory=sqlite3.Row
for rid in ['sa-0-f067f6b3','sa-0-3084dba3','sa-0-80ce0e15']:
    r=json.loads((home/'subagent-runs'/f'{rid}.json').read_text())
    env=[]
    for (content,) in db.execute("SELECT content FROM messages WHERE session_id=? AND role='tool' AND tool_name='delegate_task'",(r['parent_session_id'],)):
        try: p=json.JSONDecoder().raw_decode((content or '').lstrip())[0]
        except Exception: continue
        for it in p.get('results',[]) or []:
            if isinstance(it,dict) and it.get('run_id')==rid: env.append((it.get('status'),it.get('specialist')))
    print(rid, r.get('specialist'), r.get('status'), 'parent',r.get('parent_run_id'),'consumed',env)
db.close()
# recompute manifest hashes
mf=json.loads((REC/'results/review_manifest.json').read_text())
bad=[]
for f,h in mf['artifacts'].items():
    p=REC/f
    if not p.exists() or hashlib.sha256(p.read_bytes()).hexdigest()!=h: bad.append(f)
print("manifest artifacts:",len(mf['artifacts']),"mismatches:",bad)
# review record hash
rv=REC/'native_returns/evidence_review_result_review.json'
print("review record sha:",hashlib.sha256(rv.read_bytes()).hexdigest())
d=json.loads(rv.read_text()); print("verdict in-band:",d.get('verdict'),"| schema:",d.get('schema_version'),"| findings:",len(d.get('findings',[])))
# outside-root references
print("outside-root paths in record:")
import re
for m in set(re.findall(r'/home/boltzmann10/[^\s"\']+',rv.read_text())):
    if 'task5_subagent/benchmark_recovery' not in m: print(" ",m[:140])