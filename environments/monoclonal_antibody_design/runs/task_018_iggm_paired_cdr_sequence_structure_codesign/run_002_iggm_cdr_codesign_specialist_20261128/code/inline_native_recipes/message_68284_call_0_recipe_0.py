import json, pathlib, hashlib, subprocess, sys
sys.path.insert(0,'/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime')
import ledger as L
run=pathlib.Path('/home/boltzmann10/new_agent_scienece_env/antibody_design/task_018_iggm_paired_cdr_sequence_structure_codesign/run_001_subagent_20261128T051639Z')
led=L.Ledger(str(run))
snap=led.results_snapshot(); print('snapshot',snap)
res=run/'results/task_018_iggm_paired_cdr_sequence_structure_codesign/run_001_subagent_20261128T051639Z'
local=run/'research/result_review_final.json'
payload={'schema_version':'2.0','worker':'monoclonal-evidence-reviewer-v2','run_id':'sa-0-9f581cad',
 'phase':'result_review','verdict':'accept_with_notes','unresolved_required':[],
 'plan_sha256':led.get('plan_sha256'),'results_sha256':snap,
 'artifacts':[{'path':str(local),'sha256':hashlib.sha256(local.read_bytes()).hexdigest()},
              {'path':str(res/'report.md'),'sha256':hashlib.sha256((res/'report.md').read_bytes()).hexdigest()},
              {'path':str(res/'raw/controls.json'),'sha256':hashlib.sha256((res/'raw/controls.json').read_bytes()).hexdigest()}]}
rf=run/'final_review_record.json'; rf.write_text(json.dumps(payload,indent=2)+'\n')
r2=subprocess.run(['python3','/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py','--root',str(run),'record-review','--file',str(rf)],capture_output=True,text=True)
print('record-review',r2.returncode,r2.stdout.strip()[:500],r2.stderr.strip()[:200])
