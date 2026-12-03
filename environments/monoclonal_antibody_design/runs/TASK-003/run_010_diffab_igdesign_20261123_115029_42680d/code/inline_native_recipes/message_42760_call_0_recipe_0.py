import json, hashlib, sys, importlib.util, types
from pathlib import Path
root = Path('/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task3_subagent/task_003_pd1_framework_guided_cdr_design/run_004_diffab_igdesign_comparison')
children = [
 ('antigen-researcher-v2','sa-0-0cc03dff','research/antigen_context_run004.json'),
 ('antibody-tool-scout-v2','sa-1-ae8be1e8','research/tool_evidence_run004.json'),
 ('monoclonal-benchmark-analyst','sa-0-78e185ce','research/benchmark_protocol_run004.json'),
 ('antibody-workflow-scientist-v2','sa-0-bec2324a','research/workflow_portfolio_run004.json'),
 ('monoclonal-evidence-reviewer-v2','sa-0-9ad1576d','research/phase_review_run004.json'),
]
receipts=[]
for worker, nid, rel in children:
    b = (root/rel).read_bytes()
    rec = json.loads(b)
    print(worker, '| record worker=', rec.get('worker'), '| status=', rec.get('status'), '| schema=', rec.get('schema_version'), '| run_id=', rec.get('run_id'), '| phase=', rec.get('phase'), '| native_run_id=', rec.get('native_run_id'), '| sha=', hashlib.sha256(b).hexdigest()[:12])
    receipts.append({'worker':worker,'native_run_id':nid,'status':rec.get('status'),'record_path':rel,'sha256':hashlib.sha256(b).hexdigest()})
meta = {'child_returns':receipts,
        'parent_native_run_id':'sa-0-e4688f07',
        'next_action':'MAIN discharges COND-1..3 (lock adoption record, C8 dual-cap selection extension, C9 label guard), imports the plan, then executes G1 under the shared GPU lock.'}
out = root/'research'/'receipt_metadata.research.json'
out.write_text(json.dumps(meta, indent=2)+'\n')
print('wrote', out, hashlib.sha256(out.read_bytes()).hexdigest()[:12])