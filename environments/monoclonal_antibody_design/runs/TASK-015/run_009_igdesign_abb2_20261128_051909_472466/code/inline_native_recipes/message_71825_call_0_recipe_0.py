import json, subprocess, hashlib, sqlite3
ROOT='/home/boltzmann10/new_agent_scienece_env/antibody_design/task_015_il36r_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z'
LED='/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py'
def sha(p): return hashlib.sha256(open(p,'rb').read()).hexdigest()
c=sqlite3.connect(ROOT+'/.execution/ledger.sqlite3')
meta=dict(c.execute('select key,value from meta').fetchall())
print('plan_sha256 meta:',meta.get('plan_sha256'))
print('results_sha256:',meta.get('results_sha256'))
rev={'worker':'monoclonal-evidence-reviewer-v2','phase':'result_review',
 'verdict':'accept_with_notes','unresolved_required':[],
 'plan_sha256':json.loads(meta['plan_sha256']) if meta['plan_sha256'].startswith('"') else meta['plan_sha256'],
 'results_sha256':meta['results_sha256'],
 'artifacts':[{'path':'research/review/evidencereviewer_result_review_20261128T142721Z.json','sha256':sha(ROOT+'/research/review/evidencereviewer_result_review_20261128T142721Z.json')},
              {'path':'research/review/EVR_RR_004_erratum.md','sha256':sha(ROOT+'/research/review/EVR_RR_004_erratum.md')}],
 'native_run_id':'sa-0-4e9886d5','parent_native_run_ids':['sa-0-85a1f01c','sa-0-d0217829'],
 'notes':'Genuine post-validation result review via saved hierarchy; 10 findings imported and dispositioned; EVR-RR-004 closed as traceability erratum.'}
p=ROOT+'/research/review/record_review_payload.json'; open(p,'w').write(json.dumps(rev,indent=2))
r=subprocess.run(['python3',LED,'--root',ROOT,'record-review','--file',p],capture_output=True,text=True)
print('record-review',r.returncode,(r.stdout+r.stderr).strip())
r=subprocess.run(['python3',LED,'--root',ROOT,'check-complete'],capture_output=True,text=True)
print('check-complete',r.stdout.strip())
