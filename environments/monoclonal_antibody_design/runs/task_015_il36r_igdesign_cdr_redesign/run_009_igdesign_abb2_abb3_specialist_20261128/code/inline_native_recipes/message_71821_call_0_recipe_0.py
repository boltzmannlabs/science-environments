import json, subprocess, hashlib
ROOT='/home/boltzmann10/new_agent_scienece_env/antibody_design/task_015_il36r_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z'
LED='/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py'
def sha(p): return hashlib.sha256(open(p,'rb').read()).hexdigest()
def run(a):
    r=subprocess.run(['python3',LED,'--root',ROOT]+a,capture_output=True,text=True); return r.returncode,(r.stdout+r.stderr).strip()
src=ROOT+'/research/review/evidencereviewer_result_review_20261128T142721Z.json'
d=json.load(open(src))
# import review as a leaf return with native ID (phase result_review)
payload={'schema_version':'2.0','task_id':'task_015_il36r_igdesign_cdr_redesign',
 'run_id':'run_001_subagent_20261128T051639Z','native_run_id':d['native_run_id'],'phase':'result_review',
 'worker':'monoclonal-evidence-reviewer-v2','status':'completed','scientific_execution_performed':False,
 'findings':d['findings'],'artifacts':[{'path':'research/review/evidencereviewer_result_review_20261128T142721Z.json','sha256':sha(src)}],
 'blockers':d.get('blockers',[]),'next_action':d.get('next_action','')}
p=ROOT+'/research/review/import_result_review.json'; open(p,'w').write(json.dumps(payload,indent=2))
print('import',run(['import-return','--file',p]))
# disposition all review findings
import sqlite3
c=sqlite3.connect(ROOT+'/.execution/ledger.sqlite3')
ids=[r[0] for r in c.execute("select id from findings where decision is null")]
print('undecided',ids)
for fid in ids:
    if fid=='EVR-RR-004':
        dec='conflict_resolved'; reason='Non-blocking documentation nit accepted with notes: legacy Boltz2 endpoint label in frozen plan/evidence; authoritative executed predictor is ABB2 in metrics.json/abb2_scrmsd.json/amendment. Traceability erratum written; no numeric or deliverable change.'
    else:
        dec='incorporated'; reason='Final result-review finding adopted; reviewer independently recomputed hashes, native-control gate, candidate joins, AAR separation, benchmark scopes and honest Boltz2 blocker.'
    rc,msg=run(['decide','--finding-id',fid,'--decision',dec,'--reason',reason,'--stages','PACKAGE_R3' if dec=='conflict_resolved' else 'W5_ABB2,PACKAGE_R3'])
    if rc!=0: print('FAIL',fid,msg[:150])
print('dispositions done')
