import json, hashlib, subprocess
from sci_tools import write_file
root='/home/boltzmann10/new_agent_scienece_env/antibody_design/task_017_tnfrsf9_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z'
L='/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py'
def sha(p): return hashlib.sha256(open(p,'rb').read()).hexdigest()
cc=json.loads(subprocess.check_output(['python3',L,'--root',root,'check-complete']))
plan=cc['plan_sha256']; results=cc['results_sha256']
review={'worker':'monoclonal-evidence-reviewer-v2','run_id':'run_001_subagent_20261128T051639Z',
  'native_run_id':'sa-0-2747080d','phase':'result_review','verdict':'accept_with_notes',
  'unresolved_required':[],
  'plan_sha256':plan,'results_sha256':results,
  'summary':'Fresh post-correction independent review through antibody-specialist-v2 -> monoclonal-research-coordinator -> monoclonal-evidence-reviewer-v2. All scientific checks passed; prior structural-attribution warning closed. Only a one-cell narrative typo corrected afterwards, documented in the addendum.',
  'notes':['Documentation-only report.md mutation-count correction after review (4 to 5 for hcdr123 rank3), matching shortlist and FASTA; see addendum artifact.','Known limitations retained: matched released-predictor scRMSD reproduction unavailable; own AF2 protocol incomparable; fp16; acvr2b_holdout checkpoint; no affinity claim.'],
  'artifacts':[
    {'path':'research/result_review_leaf_post_correction_task17.json','sha256':sha(root+'/research/result_review_leaf_post_correction_task17.json'),'size':len(open(root+'/research/result_review_leaf_post_correction_task17.json','rb').read())},
    {'path':'research/documentation_addendum_post_review.md','sha256':sha(root+'/research/documentation_addendum_post_review.md'),'size':len(open(root+'/research/documentation_addendum_post_review.md','rb').read())},
  ]}
p=root+'/research/final_review_record.json'; write_file(p,json.dumps(review,indent=2)+'\n')
print('review record sha',sha(p),'plan',plan[:12],'results',results[:12])
