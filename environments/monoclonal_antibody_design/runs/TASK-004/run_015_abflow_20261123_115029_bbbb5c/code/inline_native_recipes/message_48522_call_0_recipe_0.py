import json, hashlib
NEW='/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task4_subagent/task_004_lcat_reference_fab_cdrh3_reconstruction/alternatives_without_epitope_abgen_20261124'
L='/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py'
def sha(p): return hashlib.sha256(open(p,'rb').read()).hexdigest()
import subprocess
# results_snapshot = hash over completed stage evidence; get from status
r=subprocess.run(['python3',L,'--root',NEW,'check-complete'],capture_output=True,text=True)
snap=json.loads(r.stdout)['results_sha256']
plan_sha=json.loads(r.stdout)['plan_sha256']
review={'worker':'monoclonal-evidence-reviewer-v2','run_id':'sa-0-83486f26','phase':'result_review',
 'verdict':'accept_with_notes','plan_sha256':plan_sha,'results_sha256':snap,
 'unresolved_required':[],
 'notes':'All 8 checklist areas pass (deliverables, contract fidelity, freeze-before-unseal, no-leak, honest negatives, ledger, packaging, comparability). Findings severity=info only. Metadata erratum: one transcription typo in an artifact digest (struct_shared.json), recomputed and documented in review/result_review_erratum_audit.json; original leaf preserved byte-for-byte. Low-agreement outcome honestly framed; no corrections required.',
 'artifacts':[{'path':'review/monoclonal-evidence-reviewer-v2.result_review.json','sha256':sha(NEW+'/review/monoclonal-evidence-reviewer-v2.result_review.json')},
              {'path':'review/result_review_erratum_audit.json','sha256':sha(NEW+'/review/result_review_erratum_audit.json')}]}
json.dump(review,open(NEW+'/execution/final_review.json','w'))
r=subprocess.run(['python3',L,'--root',NEW,'record-review','--file','execution/final_review.json'],capture_output=True,text=True)
print('record-review:',r.stdout.strip() or r.stderr.strip()[-300:])
r=subprocess.run(['python3',L,'--root',NEW,'check-complete'],capture_output=True,text=True)
print('check-complete:',r.stdout.strip())
