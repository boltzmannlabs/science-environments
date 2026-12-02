import json, subprocess, hashlib, sqlite3, sys
ROOT='/home/boltzmann10/new_agent_scienece_env/antibody_design/task_015_il36r_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z'
LED='/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py'
def sha(p): return hashlib.sha256(open(p,'rb').read()).hexdigest()
c=sqlite3.connect(ROOT+'/.execution/ledger.sqlite3')
plan_sha=json.loads(c.execute("select value from meta where key='plan_sha256'").fetchone()[0])
# compute results_snapshot via ledger module
sys.path.insert(0,'/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime')
import ledger as L
snap=L.Ledger(ROOT).results_snapshot()
print('snapshot',snap)
rev={'worker':'monoclonal-evidence-reviewer-v2','run_id':'sa-0-4e9886d5','phase':'result_review',
 'verdict':'accept_with_notes','unresolved_required':[],
 'plan_sha256':plan_sha,'results_sha256':snap,
 'artifacts':[{'path':'research/review/evidencereviewer_result_review_20261128T142721Z.json','sha256':sha(ROOT+'/research/review/evidencereviewer_result_review_20261128T142721Z.json')},
              {'path':'research/review/EVR_RR_004_erratum.md','sha256':sha(ROOT+'/research/review/EVR_RR_004_erratum.md')}],
 'notes':'Genuine post-validation result review via saved antibody-specialist-v2 -> coordinator -> named reviewer hierarchy; 10 findings imported and dispositioned; EVR-RR-004 closed as traceability erratum; Boltz2 branch partial/blocked.'}
p=ROOT+'/research/review/record_review_payload.json'; open(p,'w').write(json.dumps(rev,indent=2))
r=subprocess.run(['python3',LED,'--root',ROOT,'record-review','--file',p],capture_output=True,text=True)
print('record-review',r.returncode,(r.stdout+r.stderr).strip())
r=subprocess.run(['python3',LED,'--root',ROOT,'check-complete'],capture_output=True,text=True)
print('check-complete',r.stdout.strip())
