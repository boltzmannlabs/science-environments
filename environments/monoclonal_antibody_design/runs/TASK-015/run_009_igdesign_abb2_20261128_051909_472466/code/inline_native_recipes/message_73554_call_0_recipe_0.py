import json, hashlib, subprocess, sqlite3, sys
ROOT='/home/boltzmann10/new_agent_scienece_env/antibody_design/task_015_il36r_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z'
PHASE=ROOT+'/alternatives_20261128T170632Z'
LED='/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py'
def sha(p): return hashlib.sha256(open(p,'rb').read()).hexdigest()
c=sqlite3.connect(PHASE+'/.execution/ledger.sqlite3')
plan_sha=json.loads(c.execute("select value from meta where key='plan_sha256'").fetchone()[0])
sys.path.insert(0,'/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime')
import ledger as L
snap=L.Ledger(PHASE).results_snapshot()
rev={'worker':'monoclonal-evidence-reviewer-v2','run_id':'sa-0-868b410b','phase':'result_review',
 'verdict':'accept_with_notes','unresolved_required':[],'plan_sha256':plan_sha,'results_sha256':snap,
 'artifacts':[{'path':'research/final_result_review_v3b.json','sha256':sha(PHASE+'/research/final_result_review_v3b.json')},
              {'path':'research/FRV3B_10_alias_declaration.json','sha256':sha(PHASE+'/research/FRV3B_10_alias_declaration.json')}],
 'notes':'Genuine fresh post-validation v3b review via saved hierarchy; 11 findings + 3 coordinator interpretations; scoped E2 confirmed; FRV3B-10 resolved by formal alias declaration; honest negative retained.'}
p=PHASE+'/research/record_review_v3b.json'; open(p,'w').write(json.dumps(rev,indent=2))
r=subprocess.run(['python3',LED,'--root',PHASE,'record-review','--file',p],capture_output=True,text=True)
print('record-review',r.returncode,(r.stdout+r.stderr).strip())
r=subprocess.run(['python3',LED,'--root',PHASE,'check-complete'],capture_output=True,text=True)
print('check-complete',r.stdout.strip())
