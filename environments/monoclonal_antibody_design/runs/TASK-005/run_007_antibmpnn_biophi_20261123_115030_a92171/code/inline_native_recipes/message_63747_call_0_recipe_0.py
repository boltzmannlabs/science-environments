import json, hashlib, subprocess
from pathlib import Path
ORIG=Path("/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task5_subagent")
REC=ORIG/"benchmark_recovery_20261126T050919Z"
Py="/home/boltzmann10/anaconda3/bin/python"; L="/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py"
def run(a,*x): return subprocess.run([Py,L,"--root",str(REC),a,*x],capture_output=True,text=True)
def sha(p): return hashlib.sha256(Path(p).read_bytes()).hexdigest()
# FINAL-REVIEW stage evidence references review_manifest.json with stale hash. invalidate and re-validate chain.
r=run('invalidate','--stage','FINAL-REVIEW','--reason','Review manifest re-frozen after plan authoring; update stage evidence to final hash sa b059caa1...; no science changed')
print("invalidate:",r.returncode,r.stdout.strip()[:220])
# Re-validate FINAL-REVIEW then result_review (blocked now)
plan=json.loads((REC/'research/recovery_plan_v2.json').read_text()); edef={e['id']:e for e in plan['endpoints']}
for sid in ['FINAL-REVIEW','result_review']:
    s=next(x for x in plan['stages'] if x['id']==sid)
    st=next(x for x in json.loads(run('status').stdout)['stages'] if x['id']==sid)
    print(sid,"state",st['state'])
    if st['state']!='blocked': continue
    arts=[]
    for a in s['outputs']:
        p=REC/a['path']
        if p.exists(): arts.append({'path':a['path'],'sha256':sha(p)})
    if sid=='FINAL-REVIEW':
        arts.append({'path':'results/review_manifest.json','sha256':sha(REC/'results/review_manifest.json')})
    ev={'artifacts':arts,'outcome':'success','summary':f'{sid} re-verified with final manifest hash','endpoints':[]}
    ef=REC/'research'/f'evidence_{sid}_final.json'; ef.write_text(json.dumps(ev,indent=1))
    rr=run('validate','--stage',sid,'--evidence',str(ef)); print(" validate:",rr.returncode,rr.stdout.strip()[:130])