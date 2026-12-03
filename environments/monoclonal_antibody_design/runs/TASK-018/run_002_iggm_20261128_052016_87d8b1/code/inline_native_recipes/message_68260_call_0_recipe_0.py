import json, pathlib, hashlib, subprocess
run=pathlib.Path('/home/boltzmann10/new_agent_scienece_env/antibody_design/task_018_iggm_paired_cdr_sequence_structure_codesign/run_001_subagent_20261128T051639Z')
LED='/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py'
leaf=pathlib.Path('/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_13_18_20261128T051639Z/task18_subagent/research_records/run_001_subagent_20261128T051639Z/evidence_reviewer_v2_final_result_review_v1.json')
res=run/'results/task_018_iggm_paired_cdr_sequence_structure_codesign/run_001_subagent_20261128T051639Z'
# copy leaf under run for artifact scoping
local=run/'research'/'result_review_final.json'
if not local.exists():
 import shutil; shutil.copy2(leaf,local)
print('leaf local sha',hashlib.sha256(local.read_bytes()).hexdigest())
payload={'schema_version':'2.0','worker':'monoclonal-evidence-reviewer-v2','phase':'result_review','verdict':'accept_with_notes',
 'unresolved_required':[],'plan_sha256':'63123b8d11bd84b53c15838208aa096fe1fd0597fa5c0252c7f3f0661378b414',
 'results_sha256':hashlib.sha256((res/'metrics.csv').read_bytes()).hexdigest(),
 'artifacts':[{'path':str(local),'sha256':hashlib.sha256(local.read_bytes()).hexdigest()},
              {'path':str(res/'report.md'),'sha256':hashlib.sha256((res/'report.md').read_bytes()).hexdigest()},
              {'path':str(res/'raw/controls.json'),'sha256':hashlib.sha256((res/'raw/controls.json').read_bytes()).hexdigest()}]}
rf=run/'final_review_record.json'; rf.write_text(json.dumps(payload,indent=2)+'\n')
r=subprocess.run(['python3',LED,'--root',str(run),'record-review','--file',str(rf)],capture_output=True,text=True)
print('record-review rc',r.returncode,r.stdout.strip()[:600],r.stderr.strip()[:300])
