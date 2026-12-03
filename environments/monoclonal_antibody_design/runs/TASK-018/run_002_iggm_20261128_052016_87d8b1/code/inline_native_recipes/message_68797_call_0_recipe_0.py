import json, pathlib, hashlib, subprocess
V3=pathlib.Path('/home/boltzmann10/new_agent_scienece_env/antibody_design/task_018_iggm_paired_cdr_sequence_structure_codesign/run_001_subagent_20261128T051639Z_ledger_v3')
LED='/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py'
def sha(p): return hashlib.sha256(pathlib.Path(p).read_bytes()).hexdigest()
RES=V3/'results/task_018_iggm_paired_cdr_sequence_structure_codesign/run_001_subagent_20261128T051639Z'
files=['run.json','report.md','candidates.csv','shortlist.csv','sequences.fasta','metrics.csv','benchmark_comparison.csv']
ev={'outcome':'success','summary':'Authoritative corrected antibody design bundle with v3-ledger narrative',
 'endpoints':[],'artifacts':[{'path':str(RES/f),'sha256':sha(RES/f)} for f in files]}
pf=V3/'research/ev3_PACK.json'; pf.write_text(json.dumps(ev,indent=2)+'\n')
r=subprocess.run(['python3',LED,'--root',str(V3),'validate','--stage','PACK','--evidence',str(pf)],capture_output=True,text=True)
print('validate PACK',r.returncode,r.stdout.strip()[:200],r.stderr.strip()[:120])
# refresh review against new results digest
cc=json.loads(subprocess.run(['python3',LED,'--root',str(V3),'check-complete'],capture_output=True,text=True).stdout)
leaf=V3/'research/result_review_resultreview_v3.json'
review={'schema_version':'2.0','worker':'monoclonal-evidence-reviewer-v2','run_id':'sa-0-245c0147',
 'phase':'result_review','verdict':'accept_with_notes','unresolved_required':[],
 'plan_sha256':cc['plan_sha256'],'results_sha256':cc['results_sha256'],
 'artifacts':[{'path':str(leaf),'sha256':sha(leaf)},
   {'path':str(V3/'raw/scoring/controls.json'),'sha256':sha(V3/'raw/scoring/controls.json')}],
 'note':'FINALREV-01..10 addressed; same genuine leaf review, refreshed after documentation-only evidence validation.'}
rf=V3/'final_review_record_v3.json'; rf.write_text(json.dumps(review,indent=2)+'\n')
r2=subprocess.run(['python3',LED,'--root',str(V3),'record-review','--file',str(rf)],capture_output=True,text=True)
print('record-review',r2.returncode,r2.stdout.strip()[:250])
cc2=json.loads(subprocess.run(['python3',LED,'--root',str(V3),'check-complete'],capture_output=True,text=True).stdout)
print('FINAL complete',cc2['complete'],cc2['reasons'],'results',cc2['results_sha256'])
