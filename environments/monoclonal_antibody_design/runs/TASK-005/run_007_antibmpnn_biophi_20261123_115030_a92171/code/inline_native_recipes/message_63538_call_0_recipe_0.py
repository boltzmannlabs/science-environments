import json, hashlib, subprocess
from pathlib import Path
ORIG=Path("/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task5_subagent")
REC=ORIG/"benchmark_recovery_20261126T050919Z"
Py="/home/boltzmann10/anaconda3/bin/python"; Ledger="/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py"
def run(a,*x): return subprocess.run([Py,Ledger,"--root",str(REC),a,*x],capture_output=True,text=True)
def sha(p): return hashlib.sha256(Path(p).read_bytes()).hexdigest()
st=json.loads(run('status').stdout)
review={
 'worker':'monoclonal-evidence-reviewer-v2','run_id':'sa-0-80ce0e15','native_run_id':'sa-0-80ce0e15',
 'phase':'result_review','verdict':'accept_with_notes','unresolved_required':[],
 'plan_sha256':st['plan_sha256'],'results_sha256':st['completion']['results_sha256'],
 'artifacts':[
   {'path':'native_returns/evidence_review_result_review.json','sha256':sha(REC/'native_returns/evidence_review_result_review.json')},
   {'path':'results/review_manifest.json','sha256':sha(REC/'results/review_manifest.json')},
   {'path':'results/provenance_clarification.json','sha256':sha(REC/'results/provenance_clarification.json')}],
 'notes':('Post-validation review via antibody-specialist-v2 sa-0-f067f6b3 -> coordinator sa-0-3084dba3 -> leaf '
          'monoclonal-evidence-reviewer-v2 sa-0-80ce0e15, native chain verified consumed. 8 findings; verdict '
          'accept_with_notes, unresolved_required=[]. All 14 manifest artifacts hash-verified by MAIN; outside-root '
          'preservation hashes (Mut1 PDB 873f3d65..., prior metrics 9b034bf0...) recomputed and matched. '
          'Warnings EVREV-T005-05/06/07 addressed by results/provenance_clarification.json; no science rerun. '
          'Humanness computed (OASis 1.0.11, kabat/kabat, 7-arm paired panel, conservative-min); paper reproduction '
          'not achieved, source values reported separately; BM05-03/04 relabeled not_comparable_to_paper.')
}
rp=REC/'research/record_review_result_review.json'; rp.write_text(json.dumps(review,indent=1))
r=run('record-review','--file',str(rp))
print("record-review:",r.returncode,r.stdout.strip()[:300],r.stderr.strip()[:200])
print("check-complete:",json.dumps(json.loads(run('check-complete').stdout)))