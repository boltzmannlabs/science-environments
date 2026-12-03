import json, pathlib, hashlib
p=pathlib.Path('/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_13_18_20261128T051639Z/task18_subagent/research_records/run_001_subagent_20261128T051639Z/evidence_reviewer_v2_final_result_review_v1.json')
print('exists',p.exists(),'sha',hashlib.sha256(p.read_bytes()).hexdigest() if p.exists() else None)
d=json.loads(p.read_text())
print('status',d.get('status'),'worker',d.get('worker'),'phase',d.get('phase'),'native',d.get('native_run_id'))
for f in d.get('findings',[]):
 print('---',f.get('finding_id'),f.get('severity'))
 print(str(f.get('claim',''))[:700])
