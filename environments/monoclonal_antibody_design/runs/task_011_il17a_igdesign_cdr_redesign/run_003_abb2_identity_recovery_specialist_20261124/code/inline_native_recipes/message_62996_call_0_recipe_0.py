import json, hashlib, subprocess
LEDGER='/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py'
REC='/home/boltzmann10/new_agent_scienece_env/antibody_design/task_011_il17a_igdesign_cdr_redesign/benchmark_recovery_20261126T050919Z'
cc=json.loads(subprocess.check_output(['python3',LEDGER,'--root',REC,'check-complete']).decode())
st=json.loads(subprocess.check_output(['python3',LEDGER,'--root',REC,'status']).decode())
manifest={'schema_version':'1.0','kind':'post_validation_review_manifest',
 'task_id':'task_011_il17a_igdesign_cdr_redesign','recovery_root':REC,
 'plan_sha256':cc['plan_sha256'],'results_sha256':cc['results_sha256'],
 'active_stages':[s['id'] for s in st['stages'] if s['state']=='completed' and not s.get('superseded_by')],
 'artifacts':[{'path':f,'sha256':hashlib.sha256(open(REC+'/'+f,'rb').read()).hexdigest()} for f in [
 'il17a_results/report.md','il17a_results/scope_erratum_v1.md','il17a_results/context_only_values_v1.json',
 'il17a_results/il17a_target_blocker_v1.md','il17a_results/predictor_qualification_v1.json',
 'il17a_results/matched_scrmsd_v3.json','il17a_results/abb2_native_control_v3.pdb',
 'il17a_results/deliverable_manifest_v2.json','code/compute_matched_scrmsd.py']],
 'endpoints':{e['stage']:[x['id'] for x in e['endpoints']] for e in st['endpoint_results']},
 'worker_coverage':st['worker_coverage'],'findings':len(st['findings']),
 'review_question':'Verify post-validation recovery artifacts only: identity gate and blocker honesty, matched ABB2 protocol correctness (Kabsch/insertion-code corrections), context-only labeling, no IL-17A substitution. Old completed ledger is not recovery completion.'}
json.dump(manifest,open(REC+'/.execution/review_manifest_v1.json','w'),indent=2)
print('manifest written; results_sha',cc['results_sha256'])
