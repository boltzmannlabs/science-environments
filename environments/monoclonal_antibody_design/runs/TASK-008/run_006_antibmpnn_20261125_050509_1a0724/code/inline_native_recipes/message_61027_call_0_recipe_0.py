from pathlib import Path
import json
ROOT=Path('/home/boltzmann10/new_agent_scienece_env/antibody_design/task_008_egfr_scfv_design')
# Fix stale stage_manifest.json
p=ROOT/'.execution/stage_manifest.json'
j=json.loads(p.read_text())
for s in j['stages']:
    if s['id']=='stage_review':
        s['status']='complete'
        s['description']='Independent post-repair result review completed through antibody-specialist-v2 -> monoclonal-research-coordinator -> monoclonal-evidence-reviewer-v2 (leaf sa-0-38f5b309); verdict accept_with_notes, no blockers. Record: research/final_result_review_v2.json.'
j['unavailable_endpoints']=[]
j['e12_developability']='executed: src/e12_developability.py -> egfr_results/e12_developability.json (same-contract as accepted run_001)'
j['final_review']={'leaf_run_id':'sa-0-38f5b309','coordinator_run_id':'sa-0-6cf314a9','root_run_id':'sa-0-644a752f','record':'research/final_result_review_v2.json','sha256':'b8d9bb57342932b38cbd8d7cb09615b63bd1c6f39a921f2b2d8f9fe60fadc2cf','verdict':'accept_with_notes','unresolved_required':[]}
json.dump(j,open(p,'w'),indent=2)
print('stage_manifest updated: review complete, E12 no longer unavailable')
