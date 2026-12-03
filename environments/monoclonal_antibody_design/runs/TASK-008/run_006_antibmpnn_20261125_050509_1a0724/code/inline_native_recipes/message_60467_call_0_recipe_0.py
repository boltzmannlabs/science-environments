from sci_tools import terminal
import json
from pathlib import Path
TASK=Path('/home/boltzmann10/new_agent_scienece_env/antibody_design/task_008_egfr_scfv_design')
for fn in ['antigen_context_handoff.json','scout_tool_review.json','workflow_portfolio.json','evidence_review_handoff.json']:
    p=TASK/'research'/fn
    j=json.loads(p.read_text())
    print(f"=== {fn} ===")
    print('  top keys:',list(j.keys()))
    print('  schema_version:',j.get('schema_version'),'worker:',j.get('worker'),'native_run_id:',j.get('native_run_id'),'phase:',j.get('phase'),'status:',j.get('status'))
    f=j.get('findings')
    if f: print('  n findings:',len(f),'first finding keys:',list(f[0].keys()))
