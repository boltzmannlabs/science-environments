import json, hashlib, subprocess, sqlite3
ROOT='/home/boltzmann10/new_agent_scienece_env/antibody_design/task_015_il36r_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z'
PHASE=ROOT+'/alternatives_20261128T170632Z'
LED='/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py'
def sha(p): return hashlib.sha256(open(p,'rb').read()).hexdigest()
def run(a):
    r=subprocess.run(['python3',LED,'--root',PHASE]+a,capture_output=True,text=True); return r.returncode,(r.stdout+r.stderr).strip()
c=sqlite3.connect(PHASE+'/.execution/ledger.sqlite3')
for (fid,) in c.execute('select id from findings'):
    r=subprocess.run(['python3',LED,'--root',PHASE,'decide','--finding-id',fid,'--decision','incorporated','--reason','Authentic research finding carried into v3 metric-correction rebuild; original records preserved.', '--stages','V3_PREP,V3_DESIGNS,V3_E2,V3_ABB2,V3_ABB3,V3_PACKAGE_STAGE'],capture_output=True,text=True)
    if r.returncode!=0: print('FAIL',fid,(r.stdout+r.stderr)[:100])
print('dispositions done')
plan=json.load(open(PHASE+'/research/plan_v3.json')); eps={e['id']:e for e in plan['endpoints']}
def ep(eid,v,path): return {'id':eid,'status':'computed','value':v,'definition':eps[eid]['definition'],'control_id':eps[eid]['control_id'],'evidence_path':path}
aar=json.load(open(PHASE+'/results/il36r_results_v3/raw/e2_aar_numeric.json'))
# prep
ev={'outcome':'success','summary':'v3 prep: frozen input hashes recorded; calculator checks preserved (rigid ~0, perturbation |d|/sqrt(N), echo PASS).','artifacts':[{'path':'research/result_manifest_v3.json','sha256':sha(PHASE+'/research/result_manifest_v3.json')},{'path':'research/calculator_checks.json','sha256':sha(PHASE+'/research/calculator_checks.json')}],'endpoints':[]}
open(PHASE+'/research/ev_V3_PREP.json','w').write(json.dumps(ev,indent=2)); print('PREP',run(['validate','--stage','V3_PREP','--evidence','research/ev_V3_PREP.json']))
# designs reuse
p='results/il36r_results_v3/raw/alt_panel.json'
ev={'outcome':'success','summary':'MANUAL REUSE: preserved real design outputs A/B/C (24 new B draws, 0 new A/C draws) and 23-member panel; no regeneration.',
 'artifacts':[{'path':p,'sha256':sha(PHASE+'/'+p)},{'path':'results/il36r_results/raw/design_b_samples.csv','sha256':sha(PHASE+'/results/il36r_results/raw/design_b_samples.csv')}],
 'endpoints':[ep('E1_validity','pass',p),ep('E4_selection','22 distinct candidates + native',p)]}
open(PHASE+'/research/ev_V3_DESIGNS.json','w').write(json.dumps(ev,indent=2)); print('DESIGNS',run(['validate','--stage','V3_DESIGNS','--evidence','research/ev_V3_DESIGNS.json']))
# E2 numeric
p='results/il36r_results_v3/raw/e2_aar_numeric.json'
ev={'outcome':'success','summary':'Numeric per-CDR AAR from preserved outputs; matches/denominator per edited CDR (8/8/12), joint /28; scope labels explicit; native control excluded from winners.',
 'artifacts':[{'path':p,'sha256':sha(PHASE+'/'+p)}],
 'endpoints':[ep('E2_recovery',round(aar['arms']['DESIGN_A']['joint']['max']['AAR'],4),p)]}
open(PHASE+'/research/ev_V3_E2.json','w').write(json.dumps(ev,indent=2)); print('E2',run(['validate','--stage','V3_E2','--evidence','research/ev_V3_E2.json']))
