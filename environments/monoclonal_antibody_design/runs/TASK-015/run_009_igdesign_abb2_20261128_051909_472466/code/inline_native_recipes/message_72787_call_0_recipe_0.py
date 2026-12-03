import json, subprocess, hashlib, os
ROOT='/home/boltzmann10/new_agent_scienece_env/antibody_design/task_015_il36r_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z'
PHASE=ROOT+'/alternatives_20261128T170632Z'
LED='/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py'
def sha(p): return hashlib.sha256(open(p,'rb').read()).hexdigest()
def run(a):
    r=subprocess.run(['python3',LED,'--root',PHASE]+a,capture_output=True,text=True); return r.returncode,(r.stdout+r.stderr).strip()
# init fresh phase ledger with lineage in task file path (original task def)
print('init:',run(['init','--task-id','task_015_il36r_igdesign_cdr_redesign_alternatives_20261128T170632Z',
 '--task-file','/home/boltzmann10/new_agent_scienece_env/science-environments/environments/antibody_design/tasks/monoclonal_antibody_design/task_015_il36r_igdesign_cdr_redesign.md',
 '--required-output','results/il36r_results/designed_sequences.fasta','--required-output','results/il36r_results/shortlist.csv',
 '--required-output','results/il36r_results/metrics.json','--required-output','results/il36r_results/benchmark_comparison.csv',
 '--required-output','results/il36r_results/report.md']))
# import five leaf returns
leaves=[('antigen_research_record.json','antigen-researcher-v2','sa-0-8ff5967c','research'),
 ('tool_scout_record.json','antibody-tool-scout-v2','sa-0-50122470','research'),
 ('benchmark_audit_record.json','monoclonal-benchmark-analyst','sa-1-8561210a','research'),
 ('workflow_portfolio_record.json','antibody-workflow-scientist-v2','sa-0-5c6610d6','research'),
 ('evidence_preflight_record.json','monoclonal-evidence-reviewer-v2','sa-0-4c620e1e','preflight_review')]
for fn,worker,nid,phase in leaves:
    src=PHASE+'/research/'+fn; d=json.load(open(src))
    payload={'schema_version':'2.0','task_id':'task_015_il36r_igdesign_cdr_redesign','run_id':'alternatives_20261128T170632Z',
      'native_run_id':nid,'phase':phase,'worker':worker,'status':'completed','scientific_execution_performed':False,
      'findings':d.get('findings',[]),'artifacts':[{'path':'research/'+fn,'sha256':sha(src)}],
      'blockers':d.get('blockers',[]),'next_action':d.get('next_action','')}
    p=PHASE+'/research/import_'+fn; open(p,'w').write(json.dumps(payload,indent=2))
    rc,msg=run(['import-return','--file',p]); print(worker,rc,msg[:150])
