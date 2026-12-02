import json, hashlib, subprocess
from pathlib import Path
ORIG=Path("/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task5_subagent")
REC=ORIG/"benchmark_recovery_20261126T050919Z"
Py="/home/boltzmann10/anaconda3/bin/python"; L="/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py"
def run(a,*x): return subprocess.run([Py,L,"--root",str(REC),a,*x],capture_output=True,text=True)
def sha(p): return hashlib.sha256(Path(p).read_bytes()).hexdigest()
plan=json.loads((REC/'research/recovery_plan_v2.json').read_text())
def get(sid): return next(s for s in plan['stages'] if s['id']==sid)
r1=json.loads(json.dumps(get('FINAL-REVIEW'))); r1.update(id='FINAL-REVIEW-v2',version='v2-manifest-refreeze',operation='freeze-review-manifest-v2')
r1['outputs']=[{'path':'results/review_manifest_final.json'}]
r2=json.loads(json.dumps(get('result_review'))); r2.update(id='result_review-v2',version='v2-manifest-refreeze',operation='independent-result-review-v2')
r2['outputs']=[{'path':'results/result_review_final.json'}]
for old,spec in [('FINAL-REVIEW',r1),('result_review',r2)]:
    p=REC/'research'/f'rep_{spec["id"]}.json'; p.write_text(json.dumps(spec,indent=1))
    rr=run('replace-stage','--stage',old,'--file',str(p),'--reason','versioned v2 replacement after manifest re-freeze: same verified bytes, distinct version marker; no science repeated')
    print('replace',old,rr.returncode,rr.stdout.strip()[:170])
    rows=[x for x in json.loads(run('status').stdout)['stages'] if x['id']==spec['id']]
    if not rows: continue
    arts=[{'path':a['path'],'sha256':sha(REC/a['path'])} for a in spec['outputs']]
    ev={'artifacts':arts,'outcome':'success','summary':f'{spec["id"]}: final verified bytes','endpoints':[]}
    ef=REC/'research'/f'evidence_{spec["id"]}.json'; ef.write_text(json.dumps(ev,indent=1))
    v=run('validate','--stage',spec['id'],'--evidence',str(ef)); print(' validate',spec['id'],v.returncode,v.stdout.strip()[:140])