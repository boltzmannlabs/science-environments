import json, pathlib, hashlib, subprocess
BASE=pathlib.Path('/home/boltzmann10/new_agent_scienece_env/antibody_design')
RUN=BASE/'task_018_iggm_paired_cdr_sequence_structure_codesign/run_001_subagent_20261128T051639Z'
V3=BASE/'task_018_iggm_paired_cdr_sequence_structure_codesign/run_001_subagent_20261128T051639Z_ledger_v3'
LED='/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py'
def sha(p): return hashlib.sha256(pathlib.Path(p).read_bytes()).hexdigest()
leaf=RUN/'research/result_review_resultreview_v3.json'
local=V3/'research/result_review_resultreview_v3.json'
if not local.exists(): local.write_bytes(leaf.read_bytes())
cc=json.loads(subprocess.run(['python3',LED,'--root',str(V3),'check-complete'],capture_output=True,text=True).stdout)
review={'schema_version':'2.0','worker':'monoclonal-evidence-reviewer-v2','run_id':'sa-0-245c0147',
 'phase':'result_review','verdict':'accept_with_notes','unresolved_required':[],
 'plan_sha256':cc['plan_sha256'],'results_sha256':cc['results_sha256'],
 'artifacts':[{'path':str(local),'sha256':sha(local)},
   {'path':str(V3/'results/task_018_iggm_paired_cdr_sequence_structure_codesign/run_001_subagent_20261128T051639Z/report.md'),'sha256':sha(V3/'results/task_018_iggm_paired_cdr_sequence_structure_codesign/run_001_subagent_20261128T051639Z/report.md')},
   {'path':str(V3/'raw/scoring/controls.json'),'sha256':sha(V3/'raw/scoring/controls.json')}],
 'note':'FINALREV-01..10 accounted for; leaf on-disk '+sha(local)+'; native write receipt 6a7b8492… preserved in native return.'}
rf=V3/'final_review_record_v3.json'; rf.write_text(json.dumps(review,indent=2)+'\n')
r=subprocess.run(['python3',LED,'--root',str(V3),'record-review','--file',str(rf)],capture_output=True,text=True)
print('record-review',r.returncode,r.stdout.strip()[:300],r.stderr.strip()[:150])
cc2=json.loads(subprocess.run(['python3',LED,'--root',str(V3),'check-complete'],capture_output=True,text=True).stdout)
print('v3 complete',cc2['complete'],cc2['reasons'])
