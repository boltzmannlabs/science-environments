import json, hashlib, os
REC='/home/boltzmann10/new_agent_scienece_env/antibody_design/task_011_il17a_igdesign_cdr_redesign/benchmark_recovery_20261126T050919Z'
p=REC+'/research/returns/post_validation_review.json'
d=json.load(open(p))
print('sha',hashlib.sha256(open(p,'rb').read()).hexdigest()[:12])
print('worker',d.get('worker'),'phase',d.get('phase'),'run',d.get('run_id'),'native',d.get('native_run_id'))
print('verdict',d.get('verdict'),'unresolved',d.get('unresolved_required'))
print('plan_sha',str(d.get('plan_sha256'))[:12],'results_sha',str(d.get('results_sha256'))[:12])
print('artifacts',len(d.get('artifacts',[])),'findings',len(d.get('findings',[])))
# verify artifact hashes
bad=0
for a in d.get('artifacts',[]):
    path=a['path'] if os.path.isabs(a['path']) else REC+'/'+a['path']
    if not os.path.isfile(path) or hashlib.sha256(open(path,'rb').read()).hexdigest()!=a['sha256']: bad+=1
print('bad artifact hashes:',bad)
