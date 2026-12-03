import json
R='/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task4_subagent/task_004_lcat_reference_fab_cdrh3_reconstruction/alternatives_without_epitope_abgen_20261124/benchmark_recovery_20261126T050919Z'
d=json.load(open(R+'/result_review_fresh_postval.json'))
imp={'schema_version':'2.0','task_id':'task_004_lcat_reference_fab_cdrh3_reconstruction',
 'run_id':d.get('run_id','sa-0-3f71b7b4'),'worker':'monoclonal-evidence-reviewer-v2',
 'phase':'result_review','status':'completed','scientific_execution_performed':False,
 'native_run_id':'sa-0-3f71b7b4','parent_native_run_id':'sa-0-d19e5ae5',
 'findings':[{'finding_id':f['finding_id'],'severity':f.get('severity'),'claim':f['claim'],
              'recommendation':f.get('recommendation',''),'status':f.get('status','info')} for f in d['findings']],
 'artifacts':d.get('artifacts',[]),'blockers':d.get('blockers',[]),
 'next_action':d.get('next_action',''),
 'import_note':'Fresh genuine post-validation review sa-0-3f71b7b4 via coordinator sa-0-d19e5ae5; registered 2026-11-26; scientific execution not performed by reviewer'}
json.dump(imp,open(R+'/execution/fresh_review_return_import.json','w'),indent=1)
import subprocess
L='/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py'
r=subprocess.run(['python3',L,'--root',R,'import-return','--file','execution/fresh_review_return_import.json'],capture_output=True,text=True,cwd=R)
print('import:',r.stdout.strip() or r.stderr.strip()[-250:])
