import json, subprocess
from pathlib import Path
REC=Path("/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task5_subagent/benchmark_recovery_20261126T050919Z")
Py="/home/boltzmann10/anaconda3/bin/python"; L="/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py"
def run(a,*x): return subprocess.run([Py,L,"--root",str(REC),a,*x],capture_output=True,text=True)
rec=json.loads((REC/'native_returns/evidence_review_result_review_postvalidation.json').read_text())
rec['run_id']='task5_recovery_20261126_postvalidation'
rec['findings']=[f for f in rec['findings'] if f['finding_id']=='PVCONF-T005-01']
rp=REC/'research/import_postvalidation_review.json'; rp.write_text(json.dumps(rec,indent=1))
r=run('import-return','--file',str(rp)); print("import:",r.returncode,r.stdout.strip()[:120])
f=rec['findings'][0]; rr=run('decide','--finding-id',f['finding_id'],'--decision','incorporated','--reason','Fresh post-validation integrity confirmation; prior 8 findings preserved under sa-0-80ce0e15; no science rerun.','--stages',','.join(f.get('affected_stages',[]) or ['result_review']))
print("decide:",rr.returncode)
# re-record review with fresh native run id so it postdates validated_at
st=json.loads(run('status').stdout)
rvjson=json.loads((REC/'research/record_review_result_review_v2.json').read_text())
rvjson['run_id']='sa-0-6bebbab4'; rvjson['native_run_id']='sa-0-6bebbab4'
rvjson['plan_sha256']=st['plan_sha256']; rvjson['results_sha256']=st['completion']['results_sha256']
import hashlib
def sha(p): return hashlib.sha256(Path(p).read_bytes()).hexdigest()
rvjson['artifacts']=[{'path':'native_returns/evidence_review_result_review_postvalidation.json','sha256':sha(REC/'native_returns/evidence_review_result_review_postvalidation.json')},
                     {'path':'results/review_manifest_final.json','sha256':sha(REC/'results/review_manifest_final.json')},
                     {'path':'results/provenance_clarification.json','sha256':sha(REC/'results/provenance_clarification.json')}]
rvjson['notes']+=(" Fresh post-validation confirmation sa-0-6bebbab4 (coordinator sa-0-ddce756a, entry sa-0-6d3ae42a) "
                  "recorded after result_review-v2 validation; prior review sa-0-80ce0e15 preserved unchanged.")
rp2=REC/'research/record_review_final.json'; rp2.write_text(json.dumps(rvjson,indent=1))
r=run('record-review','--file',str(rp2)); print("record-review:",r.returncode,r.stdout.strip()[:150])
print("check-complete:",json.dumps(json.loads(run('check-complete').stdout)))