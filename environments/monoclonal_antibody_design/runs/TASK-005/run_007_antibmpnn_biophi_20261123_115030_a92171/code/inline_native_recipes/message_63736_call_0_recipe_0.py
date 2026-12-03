import json, sqlite3, hashlib
from pathlib import Path
home=Path("/home/boltzmann10/.sci")
REC=Path("/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task5_subagent/benchmark_recovery_20261126T050919Z")
db=sqlite3.connect(f"file:{home}/state.db?mode=ro",uri=True); db.row_factory=sqlite3.Row
for rid in ['sa-0-0c902e07','sa-0-688942b6','sa-0-2d884b90']:
    r=json.loads((home/'subagent-runs'/f'{rid}.json').read_text())
    env=[]
    for (content,) in db.execute("SELECT content FROM messages WHERE session_id=? AND role='tool' AND tool_name='delegate_task'",(r['parent_session_id'],)):
        try: p=json.JSONDecoder().raw_decode((content or '').lstrip())[0]
        except Exception: continue
        for it in p.get('results',[]) or []:
            if isinstance(it,dict) and it.get('run_id')==rid: env.append((it.get('status'),it.get('specialist')))
    print(rid,r.get('specialist'),r.get('status'),'consumed',env)
# get leaf verbatim record
r=json.loads((home/'subagent-runs/sa-0-2d884b90.json').read_text()); sid=r['session_id']
found=None
for (mid,content) in db.execute("SELECT id,content FROM messages WHERE session_id=? AND role='assistant' AND (tool_calls IS NULL OR tool_calls='[]') ORDER BY id DESC LIMIT 10",(sid,)):
    try: rec=json.loads(content or '')
    except Exception: continue
    if isinstance(rec,dict) and rec.get('worker')=='monoclonal-evidence-reviewer-v2' and rec.get('phase')=='preflight_review':
        found=(mid,rec);break
db.close()
print("verbatim preflight record found:",bool(found))
if found:
    mid,rec=found
    print("msg",mid,"findings",len(rec.get('findings',[])),"task_id",rec.get('task_id'),"run_id",rec.get('run_id'))
    rp=REC/'research/import_preflight_reviewer.json'; rp.write_text(json.dumps(rec,indent=1))
    import subprocess
    Py="/home/boltzmann10/anaconda3/bin/python"; L="/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py"
    rr=subprocess.run([Py,L,"--root",str(REC),"import-return","--file",str(rp)],capture_output=True,text=True)
    print("import preflight:",rr.returncode,rr.stdout.strip()[:150])
    for f in rec.get('findings',[]):
        fid=f['finding_id']; st=f.get('affected_stages',[]) or ['result_review']
        d=subprocess.run([Py,L,"--root",str(REC),"decide","--finding-id",fid,"--decision","incorporated","--reason","Preflight role-coverage return preserved; not a scientific re-review.","--stages",','.join(st)],capture_output=True,text=True)
        if d.returncode: print("decide fail",fid,d.stdout[:100])