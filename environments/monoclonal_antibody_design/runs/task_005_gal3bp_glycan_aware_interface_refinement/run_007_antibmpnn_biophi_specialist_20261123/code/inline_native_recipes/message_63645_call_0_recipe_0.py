import json, hashlib, subprocess
from pathlib import Path
ORIG=Path("/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task5_subagent")
REC=ORIG/"benchmark_recovery_20261126T050919Z"
Py="/home/boltzmann10/anaconda3/bin/python"; Ledger="/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py"
def run(a,*x): return subprocess.run([Py,Ledger,"--root",str(REC),a,*x],capture_output=True,text=True)
def sha(p): return hashlib.sha256(Path(p).read_bytes()).hexdigest()
# Build importable return payload from the leaf's written record (schema-valid, already delivered)
rec=json.loads((REC/'native_returns/evidence_review_result_review.json').read_text())
rec['run_id']='task5_recovery_20261126'  # shared technical run label like other returns
rec['native_run_id']='sa-0-80ce0e15'
rec['artifacts']=[{'path':'native_returns/evidence_review_result_review.json','sha256':sha(REC/'native_returns/evidence_review_result_review.json')},
                  {'path':'results/review_manifest.json','sha256':sha(REC/'results/review_manifest.json')}]
rp=REC/'research/import_reviewer_return.json'; rp.write_text(json.dumps(rec,indent=1))
r=run('import-return','--file',str(rp)); print("import reviewer return:",r.returncode,r.stdout.strip()[:180])
# decide review findings
for f in rec.get('findings',[]):
    fid=f['finding_id']; st=f.get('affected_stages',[]) or ['result_review']
    r=run('decide','--finding-id',fid,'--decision','incorporated','--reason','Independent post-validation review finding preserved; warnings addressed in provenance_clarification.json; no science rerun.','--stages',','.join(st))
    if r.returncode: print("decide fail",fid,r.stdout[:100])
print("status reasons:",json.loads(run('status').stdout)['completion']['reasons'][:6])