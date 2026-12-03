import json
R='/home/boltzmann10/new_agent_scienece_env/antibody_design/task_016_tslp_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z'
d=json.load(open(R+'/research/monoclonal-evidence-reviewer-v2.result_review.json'))
print('keys:',list(d.keys()))
print('worker',d.get('worker'),'phase',d.get('phase'),'native',d.get('native_run_id'),'verdict',d.get('verdict'),'unresolved',d.get('unresolved_required'))
print('n_findings',len(d.get('findings',[])))
for f in d.get('findings',[]): print(' ',f.get('finding_id'),'|',f.get('claim','')[:110])
print('artifacts:',[(a['path'].split('/')[-1],a['sha256'][:10]) for a in d.get('artifacts',[])])
