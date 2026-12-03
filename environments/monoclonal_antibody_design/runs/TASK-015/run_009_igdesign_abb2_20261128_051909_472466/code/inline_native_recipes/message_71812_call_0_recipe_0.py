import json, hashlib, os
ROOT='/home/boltzmann10/new_agent_scienece_env/antibody_design/task_015_il36r_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z'
p=ROOT+'/research/review/evidencereviewer_result_review_20261128T142721Z.json'
print('hash',hashlib.sha256(open(p,'rb').read()).hexdigest())
d=json.load(open(p))
print('keys',list(d))
print('phase',d.get('phase'),'worker',d.get('worker'),'native',d.get('native_run_id'),'status',d.get('status'))
for f in d.get('findings',[]):
    print('---',f.get('finding_id'),f.get('severity'))
    print('claim:',str(f.get('claim'))[:600])
