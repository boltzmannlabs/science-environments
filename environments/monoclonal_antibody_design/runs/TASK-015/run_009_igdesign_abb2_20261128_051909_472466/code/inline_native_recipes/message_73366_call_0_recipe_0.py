import json, hashlib, subprocess, os
ROOT='/home/boltzmann10/new_agent_scienece_env/antibody_design/task_015_il36r_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z'
PHASE=ROOT+'/alternatives_20261128T170632Z'
LED='/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py'
def sha(p): return hashlib.sha256(open(p,'rb').read()).hexdigest()
TID='task_015_il36r_igdesign_cdr_redesign_alternatives_v3'
# init with v3 required outputs
outs=['results/il36r_results_v3/'+d for d in ['designed_sequences.fasta','shortlist.csv','metrics.json','benchmark_comparison.csv','report.md']]
r=subprocess.run(['python3',LED,'--root',PHASE,'init','--task-id',TID,
 '--task-file','/home/boltzmann10/new_agent_scienece_env/science-environments/environments/antibody_design/tasks/monoclonal_antibody_design/task_015_il36r_igdesign_cdr_redesign.md']+sum([['--required-output',o] for o in outs],[]),capture_output=True,text=True)
print('init',r.returncode,(r.stdout+r.stderr)[:200])
# import 5 authentic research returns from saved records (reuse originals)
leaves=[('antigen_research_record.json','antigen-researcher-v2','sa-0-8ff5967c','research'),
 ('tool_scout_record.json','antibody-tool-scout-v2','sa-0-50122470','research'),
 ('benchmark_audit_record.json','monoclonal-benchmark-analyst','sa-1-8561210a','research'),
 ('workflow_portfolio_record.json','antibody-workflow-scientist-v2','sa-0-5c6610d6','research'),
 ('evidence_preflight_record.json','monoclonal-evidence-reviewer-v2','sa-0-4c620e1e','preflight_review')]
for fn,worker,nid,phase in leaves:
    src=PHASE+'/research/'+fn; d=json.load(open(src))
    payload={'schema_version':'2.0','task_id':TID,'run_id':'alternatives_v3','native_run_id':nid,'phase':phase,
      'worker':worker,'status':'completed','scientific_execution_performed':False,'findings':d.get('findings',[]),
      'artifacts':[{'path':'research/'+fn,'sha256':sha(src)}],'blockers':[],'next_action':''}
    p=PHASE+'/research/v3_import_'+fn; open(p,'w').write(json.dumps(payload,indent=2))
    r=subprocess.run(['python3',LED,'--root',PHASE,'import-return','--file',p],capture_output=True,text=True)
    print(worker,r.returncode,(r.stdout+r.stderr).strip()[:100])
