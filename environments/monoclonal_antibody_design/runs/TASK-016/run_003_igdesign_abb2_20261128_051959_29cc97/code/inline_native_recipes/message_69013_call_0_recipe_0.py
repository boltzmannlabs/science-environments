import json,hashlib
R='/home/boltzmann10/new_agent_scienece_env/antibody_design/task_016_tslp_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z'
rev=json.load(open(R+'/research/monoclonal-evidence-reviewer-v2.result_review.json'))
def a(p): return {'path':f'{R}/{p}','sha256':hashlib.sha256(open(f'{R}/{p}','rb').read()).hexdigest()}
payload={
 'worker':'monoclonal-evidence-reviewer-v2','run_id':rev['native_run_id'],'phase':'result_review',
 'verdict':'accept_with_notes','unresolved_required':[],
 'plan_sha256':'ff4062f7e3cd271f1bfe66e10a4c55b955e8a9d312966c96835f4f59e973358e',
 'results_sha256':None,
 'artifacts':[a('research/monoclonal-evidence-reviewer-v2.result_review.json'),
              a('tslp_results/review_disposition_addendum.md'),
              a('tslp_results/diversity.json'),a('tslp_results/exclusions_and_diversity.csv')],
 'summary':'Final independent result review sa-0-7baf3ce6: 13 findings; all 14 referenced artifact hashes verified; two traceability concerns closed by documented addendum; no consequential numeric correction.',
}
import subprocess
# get current results_sha256 from completion
out=subprocess.check_output(['python3','/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py','--root',R,'status'],text=True)
payload['results_sha256']=json.loads(out)['completion']['results_sha256']
open(R+'/inputs/execution_records/final_review.json','w').write(json.dumps(payload,indent=2))
print('results_sha',payload['results_sha256'])
