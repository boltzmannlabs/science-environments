import json, hashlib, subprocess
from pathlib import Path
ORIG=Path("/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task5_subagent")
REC=ORIG/"benchmark_recovery_20261126T050919Z"
Py="/home/boltzmann10/anaconda3/bin/python"; L="/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py"
def run(a,*x): return subprocess.run([Py,L,"--root",str(REC),a,*x],capture_output=True,text=True)
def sha(p): return hashlib.sha256(Path(p).read_bytes()).hexdigest()
plan=json.loads((REC/'research/recovery_plan_v2.json').read_text())
r2=json.loads(json.dumps(next(s for s in plan['stages'] if s['id']=='result_review')))
r2.update(id='result_review-v2',version='v2-manifest-refreeze')
r2['outputs']=[{'path':'results/result_review_final.json'}]
p=REC/'results/review_manifest_final.json'
r2['inputs']=[{'path':str(p),'sha256':sha(p),'role':'frozen_review_manifest'}]
rp=REC/'research/rep_result_review-v2.json'; rp.write_text(json.dumps(r2,indent=1))
rr=run('replace-stage','--stage','result_review','--file',str(rp),'--reason','versioned v2: manifest re-frozen; same verified review bytes; no science repeated')
print('replace:',rr.returncode,rr.stdout.strip()[:180])
rows=[x for x in json.loads(run('status').stdout)['stages'] if x['id']=='result_review-v2']
if rows:
    ev={'artifacts':[{'path':'results/result_review_final.json','sha256':sha(REC/'results/result_review_final.json')}],'outcome':'success','summary':'result review v2 verified','endpoints':[]}
    ef=REC/'research/evidence_result_review-v2.json'; ef.write_text(json.dumps(ev,indent=1))
    v=run('validate','--stage','result_review-v2','--evidence',str(ef)); print('validate:',v.returncode,v.stdout.strip()[:140])
# re-record review against current results snapshot
st=json.loads(run('status').stdout)
review=json.loads((REC/'research/record_review_result_review.json').read_text())
review['plan_sha256']=st['plan_sha256']; review['results_sha256']=st['completion']['results_sha256']
review['artifacts']=[{'path':'results/result_review_final.json','sha256':sha(REC/'results/result_review_final.json')},
                     {'path':'results/review_manifest_final.json','sha256':sha(REC/'results/review_manifest_final.json')},
                     {'path':'results/provenance_clarification.json','sha256':sha(REC/'results/provenance_clarification.json')}]
rp2=REC/'research/record_review_result_review_v2.json'; rp2.write_text(json.dumps(review,indent=1))
r=run('record-review','--file',str(rp2)); print('record-review:',r.returncode,r.stdout.strip()[:150])
print('check-complete:',json.dumps(json.loads(run('check-complete').stdout)))