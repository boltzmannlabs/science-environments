import json, sqlite3, hashlib, re
from pathlib import Path
home=Path("/home/boltzmann10/.sci")
REC=Path("/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task5_subagent/benchmark_recovery_20261126T050919Z")
db=sqlite3.connect(f"file:{home}/state.db?mode=ro",uri=True); db.row_factory=sqlite3.Row
targets={62145:('sa-0-3fd8e7f6','antigen-researcher-v2'),62307:('sa-1-37705cfe','monoclonal-benchmark-analyst')}
mf=json.loads((REC/'native_returns/manifest.json').read_text())
for mid,(rid,w) in targets.items():
    content=db.execute("SELECT content FROM messages WHERE id=?",(mid,)).fetchone()['content']
    # find first { and raw_decode
    start=content.find('{')
    obj,end=json.JSONDecoder().raw_decode(content[start:])
    canonical=json.dumps(obj,indent=1)
    out=REC/'native_returns'/f'{rid}.json'
    out.write_text(canonical)
    h=hashlib.sha256(canonical.encode()).hexdigest()
    mf.append({'run_id':rid,'worker':w,'message_id':mid,'path':str(out.relative_to(REC)),
               'sha256':h,'findings':len(obj.get('findings',[])),'task_id':obj.get('task_id'),
               'extraction':'raw_decode from first { in final assistant message'})
    print(f"{rid}: findings={len(obj.get('findings',[]))} task={obj.get('task_id')} schema={obj.get('schema_version')} sha={h[:16]}")
db.close()
(REC/'native_returns/manifest.json').write_text(json.dumps(mf,indent=1))
print("manifest entries:",len(mf))