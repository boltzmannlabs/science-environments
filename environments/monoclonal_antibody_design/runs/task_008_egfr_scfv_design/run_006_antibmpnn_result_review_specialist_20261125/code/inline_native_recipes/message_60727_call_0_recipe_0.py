from pathlib import Path
import json, hashlib
TASK=Path('/home/boltzmann10/new_agent_scienece_env/antibody_design/task_008_egfr_scfv_design')
def sh(p):
    h=hashlib.sha256()
    with open(p,'rb') as f:
        for b in iter(lambda:f.read(65536),b''):h.update(b)
    return h.hexdigest()
# Check artifacts recorded in handoff files exist and hashes match
for fn in ['antigen_context_handoff.json','scout_tool_review.json','workflow_portfolio.json','evidence_review_handoff.json','final_result_review.json','antibody_specialist_result_review_return.json']:
    j=json.loads((TASK/'research'/fn).read_text())
    arts=j.get('artifacts',[])
    print(f"=== {fn}: {len(arts)} artifacts ===")
    for a in arts[:6]:
        p=Path(a.get('path',''))
        ok=p.exists() and (not a.get('sha256') or sh(p)==a['sha256'])
        print('  ',p.name,'exists=',p.exists(),'hash_ok=',ok)
