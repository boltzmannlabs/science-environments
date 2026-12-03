from pathlib import Path
import json, hashlib
TASK=Path('/home/boltzmann10/new_agent_scienece_env/antibody_design/task_008_egfr_scfv_design')
p=TASK/'research/final_result_review_v2.json'
def sh(x):
    h=hashlib.sha256()
    with open(x,'rb') as f:
        for b in iter(lambda:f.read(65536),b''):h.update(b)
    return h.hexdigest()
print('exists:',p.exists(),'sha256:',sh(p))
j=json.loads(p.read_text())
print('worker:',j.get('worker'),'run_id:',j.get('run_id'),'native_run_id:',j.get('native_run_id'),'subagent:',j.get('subagent_run_id'))
print('phase:',j.get('phase'),'status:',j.get('status'))
print('verdict:',j.get('verdict'),'unresolved_required:',j.get('unresolved_required'))
print('blockers:',j.get('blockers'))
print('top keys:',list(j.keys()))
for f in j.get('findings',[]):
    print(' ',f.get('finding_id'),'| severity=',f.get('severity'),'|',f.get('claim','')[:100])
