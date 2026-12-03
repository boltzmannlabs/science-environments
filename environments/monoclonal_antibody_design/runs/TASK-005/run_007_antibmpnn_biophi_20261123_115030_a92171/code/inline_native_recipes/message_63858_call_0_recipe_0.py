import json, sqlite3, hashlib, subprocess
from pathlib import Path
home=Path('/home/boltzmann10/.sci')
REC=Path("/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task5_subagent/benchmark_recovery_20261126T050919Z")
Py="/home/boltzmann10/anaconda3/bin/python"; L="/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py"
def run(a,*x): return subprocess.run([Py,L,"--root",str(REC),a,*x],capture_output=True,text=True)
def sha(p): return hashlib.sha256(Path(p).read_bytes()).hexdigest()
db=sqlite3.connect(f'file:{home}/state.db?mode=ro',uri=True); db.row_factory=sqlite3.Row
for rid in ['sa-0-6d3ae42a','sa-0-ddce756a','sa-0-6bebbab4']:
    r=json.loads((home/'subagent-runs'/f'{rid}.json').read_text()); env=[]
    for (content,) in db.execute("SELECT content FROM messages WHERE session_id=? AND role='tool' AND tool_name='delegate_task'",(r['parent_session_id'],)):
        try: p=json.JSONDecoder().raw_decode((content or '').lstrip())[0]
        except Exception: continue
        for it in p.get('results',[]) or []:
            if isinstance(it,dict) and it.get('run_id')==rid: env.append(it.get('status'))
    print(rid,r.get('specialist'),r.get('status'),'started',r.get('started_at'),'consumed',env)
db.close()
rv=REC/'native_returns/evidence_review_result_review_postvalidation.json'
print("fresh record sha:",sha(rv),"expected d1a0e409...")
d=json.loads(rv.read_text()); print("phase",d.get('phase'),"run_id",d.get('run_id'),"native_run_id",d.get('native_run_id'),"findings",len(d.get('findings',[])))
# import as result_review return (not needed for coverage; but record it)
rec=json.loads(rv.read_text()); rec['run_id']='task5_recovery_20261126_postvalidation'
rp=REC/'research/import_postvalidation_review.json'; rp.write_text(json.dumps(rec,indent=1))
r=run('import-return','--file',str(rp)); print("import:",r.returncode,r.stdout.strip()[:120])
for f in rec.get('findings',[]):
    fid=f['finding_id']; st=f.get('affected_stages',[]) or ['result_review']
    rr=run('decide','--finding-id',fid,'--decision','incorporated','--reason','Fresh post-validation confirmation preserved; prior review unchanged; no science rerun.','--stages',','.join(st))
    if rr.returncode: print("decide fail",fid,rr.stdout[:100])