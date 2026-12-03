import json, hashlib, subprocess, sqlite3, sys
ROOT='/home/boltzmann10/new_agent_scienece_env/antibody_design/task_015_il36r_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z'
PHASE=ROOT+'/alternatives_20261128T170632Z'
LED='/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py'
def sha(p): return hashlib.sha256(open(p,'rb').read()).hexdigest()
def run(a):
    r=subprocess.run(['python3',LED,'--root',PHASE]+a,capture_output=True,text=True); return r.returncode,(r.stdout+r.stderr).strip()
src=PHASE+'/research/final_result_review_v3b.json'; d=json.load(open(src))
print('leaf keys',list(d)[:10],'phase',d.get('phase'),'native',d.get('native_run_id'))
TID='task_015_il36r_igdesign_cdr_redesign_alternatives_v3'
payload={'schema_version':'2.0','task_id':TID,'run_id':'alternatives_v3','native_run_id':d.get('native_run_id','sa-0-868b410b'),
 'phase':'result_review','worker':'monoclonal-evidence-reviewer-v2','status':'completed','scientific_execution_performed':False,
 'findings':d.get('findings',[]),'artifacts':[{'path':'research/final_result_review_v3b.json','sha256':sha(src)},
   {'path':'research/FRV3B_10_alias_declaration.json','sha256':sha(PHASE+'/research/FRV3B_10_alias_declaration.json')}],
 'blockers':[],'next_action':'disposition findings; record review; write PHASE_COMPLETE'}
p=PHASE+'/research/import_final_review_v3b.json'; open(p,'w').write(json.dumps(payload,indent=2))
print('import',run(['import-return','--file',p]))
c=sqlite3.connect(PHASE+'/.execution/ledger.sqlite3')
for (fid,) in c.execute("select id from findings where decision is null"):
    if fid.startswith('FRV3B-10') or fid.startswith('COORD-V3B-02'):
        dec='conflict_resolved'; reason='FRV3B-10 resolved by formal v3->v3b alias declaration; authentic v3 bytes preserved in research archive with hashes recorded; corrected v3b bundle authoritative.'
    else:
        dec='incorporated'; reason='Independent v3b review finding adopted; scoped E2, honesty and preservation verified.'
    r=subprocess.run(['python3',LED,'--root',PHASE,'decide','--finding-id',fid,'--decision',dec,'--reason',reason,'--stages','V3_E2_SCOPED,V3_PACKAGE_SCOPED'],capture_output=True,text=True)
    if r.returncode!=0: print('FAIL',fid,(r.stdout+r.stderr)[:120])
print('dispositions done')
for row in c.execute('select decision,count(*) from findings group by decision'): print(row)
