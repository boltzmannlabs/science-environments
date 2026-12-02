import json, subprocess, hashlib
ROOT='/home/boltzmann10/new_agent_scienece_env/antibody_design/task_015_il36r_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z'
PHASE=ROOT+'/alternatives_20261128T170632Z'
LED='/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py'
def sha(p): return hashlib.sha256(open(p,'rb').read()).hexdigest()
TID='task_015_il36r_igdesign_cdr_redesign_alternatives_20261128T170632Z'
leaves=[('antigen_research_record.json','antigen-researcher-v2','sa-0-8ff5967c','research'),
 ('tool_scout_record.json','antibody-tool-scout-v2','sa-0-50122470','research'),
 ('benchmark_audit_record.json','monoclonal-benchmark-analyst','sa-1-8561210a','research'),
 ('workflow_portfolio_record.json','antibody-workflow-scientist-v2','sa-0-5c6610d6','research'),
 ('evidence_preflight_record.json','monoclonal-evidence-reviewer-v2','sa-0-4c620e1e','preflight_review')]
for fn,worker,nid,phase in leaves:
    src=PHASE+'/research/'+fn; d=json.load(open(src))
    payload={'schema_version':'2.0','task_id':TID,'run_id':'alternatives_20261128T170632Z',
      'native_run_id':nid,'phase':phase,'worker':worker,'status':'completed','scientific_execution_performed':False,
      'findings':d.get('findings',[]),'artifacts':[{'path':'research/'+fn,'sha256':sha(src)}],
      'blockers':d.get('blockers',[]),'next_action':d.get('next_action','')}
    p=PHASE+'/research/import_'+fn; open(p,'w').write(json.dumps(payload,indent=2))
    r=subprocess.run(['python3',LED,'--root',PHASE,'import-return','--file',p],capture_output=True,text=True)
    print(worker,r.returncode,(r.stdout+r.stderr).strip()[:150])
