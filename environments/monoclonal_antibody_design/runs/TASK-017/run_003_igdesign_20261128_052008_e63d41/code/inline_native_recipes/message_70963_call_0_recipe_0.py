import json, hashlib, subprocess
from sci_tools import write_file
root='/home/boltzmann10/new_agent_scienece_env/antibody_design/task_017_tnfrsf9_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z'
L='/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py'
def sha(p): return hashlib.sha256(open(p,'rb').read()).hexdigest()
cc=json.loads(subprocess.check_output(['python3',L,'--root',root,'check-complete']))
plan=cc['plan_sha256']; results=cc['results_sha256']
review={'worker':'monoclonal-evidence-reviewer-v2','run_id':'run_001_subagent_20261128T051639Z',
 'native_run_id':'sa-0-50897b4d','phase':'result_review','verdict':'pass','unresolved_required':[],
 'plan_sha256':plan,'results_sha256':results,
 'summary':'Fresh post-validation independent review through antibody-specialist-v2 -> monoclonal-research-coordinator -> monoclonal-evidence-reviewer-v2 (native sa-0-50897b4d, started 1795874265.98 > last stage validation 1795847527.36). Verdict NO_NEW_DEFECTS; both prior defects confirmed closed; manifest hash integrity and timing verified by MAIN.',
 'notes':['8 findings (6 leaf info + 2 coordinator transport/consolidation) are documentation/transport-only; no scientific change.','No stage revalidation or artifact regeneration performed by this repair.','Known limitations retained: released-predictor reproduction unavailable, own AF2 protocol incomparable, fp16, acvr2b_holdout checkpoint, no affinity claim.'],
 'artifacts':[
   {'path':'research/result_review_leaf_repair_20261128T134526Z.json','sha256':sha(root+'/research/result_review_leaf_repair_20261128T134526Z.json'),'size':len(open(root+'/research/result_review_leaf_repair_20261128T134526Z.json','rb').read())},
   {'path':'research/addendum_fresh_review_repair.md','sha256':sha(root+'/research/addendum_fresh_review_repair.md'),'size':len(open(root+'/research/addendum_fresh_review_repair.md','rb').read())},
 ]}
p=root+'/research/final_review_record_repair.json'; write_file(p,json.dumps(review,indent=2)+'\n')
print('review record',sha(p),'plan',plan[:12],'results',results[:12])
