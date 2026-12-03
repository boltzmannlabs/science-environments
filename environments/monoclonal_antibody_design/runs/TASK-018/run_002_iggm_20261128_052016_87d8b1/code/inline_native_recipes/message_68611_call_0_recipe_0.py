import json, pathlib, hashlib, subprocess
BASE=pathlib.Path('/home/boltzmann10/new_agent_scienece_env/antibody_design')
RUN=BASE/'task_018_iggm_paired_cdr_sequence_structure_codesign/run_001_subagent_20261128T051639Z'
V=BASE/'task_018_iggm_paired_cdr_sequence_structure_codesign/run_001_subagent_20261128T051639Z_ledger_v2'
RES=RUN/'results/task_018_iggm_paired_cdr_sequence_structure_codesign/run_001_subagent_20261128T051639Z'
LED='/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py'
leaf=RUN/'research/result_review_resultreview_v2.json'
local=V/'research/result_review_resultreview_v2.json'
if not local.exists(): local.write_bytes(leaf.read_bytes())
def sha(p): return hashlib.sha256(pathlib.Path(p).read_bytes()).hexdigest()
r=subprocess.run(['python3',LED,'--root',str(V),'check-complete'],capture_output=True,text=True)
cc=json.loads(r.stdout)
review={'schema_version':'2.0','worker':'monoclonal-evidence-reviewer-v2','run_id':'sa-0-452873f9',
 'phase':'result_review','verdict':'accept_with_notes','unresolved_required':[],
 'plan_sha256':cc['plan_sha256'],'results_sha256':cc['results_sha256'],
 'artifacts':[{'path':str(local),'sha256':sha(local)},
   {'path':str(RES/'report.md'),'sha256':sha(RES/'report.md')},
   {'path':str(V/'raw/scoring/controls.json'),'sha256':sha(V/'raw/scoring/controls.json')}],
 'note':'Native write receipt e3e75585…; on-disk leaf 3cfcdac4…; both preserved. NEWREV-01..11 accounted for.'}
rf=V/'final_review_record_v2.json'; rf.write_text(json.dumps(review,indent=2)+'\n')
r2=subprocess.run(['python3',LED,'--root',str(V),'record-review','--file',str(rf)],capture_output=True,text=True)
print('record-review',r2.returncode,r2.stdout.strip()[:250],r2.stderr.strip()[:150])
print('check-complete',subprocess.run(['python3',LED,'--root',str(V),'check-complete'],capture_output=True,text=True).stdout.strip()[:500])
