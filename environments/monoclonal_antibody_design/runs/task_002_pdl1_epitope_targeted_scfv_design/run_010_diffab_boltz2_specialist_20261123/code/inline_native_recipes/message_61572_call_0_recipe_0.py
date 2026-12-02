import json
from pathlib import Path
h=Path('/home/boltzmann10/.sci/subagent-runs')
for rid in ['sa-0-84f66a76','sa-0-7fb9b6d2','sa-0-bb8087bb']:
    p=h/(rid+'.json'); d=json.loads(p.read_text()) if p.exists() else {}
    print(rid,'|',d.get('specialist'),'|',d.get('status'),'| parent',d.get('parent_run_id'),'| psid',d.get('parent_session_id'))
d=json.load(open('execution/execution_closure_v2/research/evidence_reviewer/final_result_review_record_v2.json'))
print('review phase:',d.get('phase'),'verdict:',d.get('verdict'),'native_run_id:',d.get('native_run_id'))
print('findings:',len(d.get('findings',[])),'blockers:',len(d.get('blockers',[])))
print('keys:',list(d.keys()))
