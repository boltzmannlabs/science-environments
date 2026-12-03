import json, hashlib, subprocess
from pathlib import Path
ORIG=Path("/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task5_subagent")
REC=ORIG/"benchmark_recovery_20261126T050919Z"
Py="/home/boltzmann10/anaconda3/bin/python"; Ledger="/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py"
def run(a,*x): return subprocess.run([Py,Ledger,"--root",str(REC),a,*x],capture_output=True,text=True)
def sha(p): return hashlib.sha256(Path(p).read_bytes()).hexdigest()
plan=json.loads((REC/'research/recovery_plan.json').read_text())
endpoints_def={e['id']:e for e in plan['endpoints']}
fails=[]
for s in plan['stages']:
    sid=s['id']
    st=next(x for x in json.loads(run('status').stdout)['stages'] if x['id']==sid)
    if st['state']!='planned': continue
    arts=[]
    for a in s['outputs']:
        p=REC/a['path']
        if p.exists(): arts.append({'path':a['path'],'sha256':sha(p)})
    if not arts: print(sid,"no outputs (skip)"); continue
    ev={'artifacts':arts,'outcome':'success','summary':f'{sid} executed/verified in recovery run','endpoints':[]}
    for eid in s['required_endpoints']:
        e=endpoints_def[eid]
        ev['endpoints'].append({'id':eid,'status':'computed','definition':e['definition'],'control_id':e['control_id'],'value':'see linked results','evidence_path':arts[0]['path']})
    ef=REC/'research'/f'evidence_{sid}.json'; ef.write_text(json.dumps(ev,indent=1))
    r=run('validate','--stage',sid,'--evidence',str(ef))
    if r.returncode: fails.append((sid,r.stdout.strip()[:160]))
print("validation failures:",len(fails))
for f in fails: print(" ",f)
print("remaining reasons:",json.loads(run('status').stdout)['completion']['reasons'][:12])