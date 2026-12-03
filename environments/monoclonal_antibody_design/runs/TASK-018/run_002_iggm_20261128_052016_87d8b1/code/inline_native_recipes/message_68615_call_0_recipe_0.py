import json, pathlib, hashlib, subprocess, shutil
BASE=pathlib.Path('/home/boltzmann10/new_agent_scienece_env/antibody_design')
RUN=BASE/'task_018_iggm_paired_cdr_sequence_structure_codesign/run_001_subagent_20261128T051639Z'
V=BASE/'task_018_iggm_paired_cdr_sequence_structure_codesign/run_001_subagent_20261128T051639Z_ledger_v2'
LED='/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py'
def sha(p): return hashlib.sha256(pathlib.Path(p).read_bytes()).hexdigest()
for rel in ['report.md','raw/controls.json']:
    src=RUN/'results/task_018_iggm_paired_cdr_sequence_structure_codesign/run_001_subagent_20261128T051639Z'/rel
    dst=V/'results/task_018_iggm_paired_cdr_sequence_structure_codesign/run_001_subagent_20261128T051639Z'/rel
    if not dst.exists(): shutil.copy2(src,dst)
cc=json.loads(subprocess.run(['python3',LED,'--root',str(V),'check-complete'],capture_output=True,text=True).stdout)
review={'schema_version':'2.0','worker':'monoclonal-evidence-reviewer-v2','run_id':'sa-0-452873f9',
 'phase':'result_review','verdict':'accept_with_notes','unresolved_required':[],
 'plan_sha256':cc['plan_sha256'],'results_sha256':cc['results_sha256'],
 'artifacts':[{'path':str(V/'research/result_review_resultreview_v2.json'),'sha256':sha(V/'research/result_review_resultreview_v2.json')},
   {'path':str(V/'results/task_018_iggm_paired_cdr_sequence_structure_codesign/run_001_subagent_20261128T051639Z/report.md'),'sha256':sha(V/'results/task_018_iggm_paired_cdr_sequence_structure_codesign/run_001_subagent_20261128T051639Z/report.md')},
   {'path':str(V/'raw/scoring/controls.json'),'sha256':sha(V/'raw/scoring/controls.json')}],
 'note':'NEWREV-01..11 accounted for; leaf on-disk 3cfcdac4…, native write receipt e3e75585…; both preserved.'}
rf=V/'final_review_record_v2.json'; rf.write_text(json.dumps(review,indent=2)+'\n')
r=subprocess.run(['python3',LED,'--root',str(V),'record-review','--file',str(rf)],capture_output=True,text=True)
print('record-review',r.returncode,r.stdout.strip()[:300],r.stderr.strip()[:150])
print('check-complete',subprocess.run(['python3',LED,'--root',str(V),'check-complete'],capture_output=True,text=True).stdout.strip()[:700])
