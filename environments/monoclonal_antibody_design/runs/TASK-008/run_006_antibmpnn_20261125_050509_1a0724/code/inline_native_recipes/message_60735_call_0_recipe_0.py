from pathlib import Path
import json
TASK=Path('/home/boltzmann10/new_agent_scienece_env/antibody_design/task_008_egfr_scfv_design')
# print ledger-relevant fields from each handoff (findings ids + artifacts + findings details)
for fn in ['antigen_context_handoff.json','scout_tool_review.json','workflow_portfolio.json','evidence_review_handoff.json']:
    j=json.loads((TASK/'research'/fn).read_text())
    print(f"\n=== {fn} worker={j.get('worker')} run_id={j.get('run_id')} subagent={j.get('subagent_run_id')} ===")
    for f in j.get('findings',[]):
        print(' ',f['finding_id'],'|',f['claim'][:110])
