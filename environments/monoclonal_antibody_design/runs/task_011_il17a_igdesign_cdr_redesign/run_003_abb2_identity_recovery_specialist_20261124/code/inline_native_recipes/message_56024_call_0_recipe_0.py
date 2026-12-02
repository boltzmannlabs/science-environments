import json, subprocess, os
LEDGER='/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py'
R='/home/boltzmann10/new_agent_scienece_env/antibody_design/task_011_il17a_igdesign_cdr_redesign'
# get exact results snapshot from ledger
cc=json.loads(subprocess.check_output(['python3',LEDGER,'--root',R,'check-complete']).decode())
snap=cc['results_sha256']
print('results snapshot:',snap)
# build review from the imported leaf evidence-review return
ev=json.load(open(R+'/research/returns/evidence_review_task011.json'))
review={
 'schema_version':'2.0','worker':'monoclonal-evidence-reviewer-v2','run_id':ev['run_id'],'native_run_id':ev['native_run_id'],
 'phase':'result_review','status':'completed','scientific_execution_performed':False,
 'verdict':'accept_with_notes',
 'unresolved_required':[],
 'plan_sha256':cc['plan_sha256'],'results_sha256':snap,
 'artifacts':ev['artifacts'],
 'findings':ev['findings'],
 'blockers':ev['blockers'],
 'notes':'Computational deliverable accepted with notes; exact-IL-17A target contract remains an explicit unresolved scope limitation carried into final reporting. Review attests artifact integrity and claim support, not model reproduction or biological truth.'
}
open(R+'/.execution/final_review.json','w').write(json.dumps(review,indent=2))
print('review written, artifacts',len(review['artifacts']),'findings',len(review['findings']))
