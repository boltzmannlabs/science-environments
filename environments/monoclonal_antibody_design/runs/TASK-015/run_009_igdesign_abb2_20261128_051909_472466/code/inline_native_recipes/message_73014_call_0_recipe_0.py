import json, hashlib, subprocess
ROOT='/home/boltzmann10/new_agent_scienece_env/antibody_design/task_015_il36r_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z'
PHASE=ROOT+'/alternatives_20261128T170632Z'
LED='/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py'
def sha(p): return hashlib.sha256(open(p,'rb').read()).hexdigest()
def run(a):
    r=subprocess.run(['python3',LED,'--root',PHASE]+a,capture_output=True,text=True); return r.returncode,(r.stdout+r.stderr).strip()
plan=json.load(open(PHASE+'/research/plan.json')); eps={e['id']:e for e in plan['endpoints']}
def ep(eid,val,path): return {'id':eid,'status':'computed','value':val,'definition':eps[eid]['definition'],'control_id':eps[eid]['control_id'],'evidence_path':path}
# check ABB2 hash still matches its evidence
ev2=json.load(open(PHASE+'/research/ev_EVAL_ABB2.json'))
print('ABB2 hash still matches evidence:',ev2['artifacts'][0]['sha256']==sha(PHASE+'/results/il36r_results/raw/abb2_alt_scrmsd.json'))
p='results/il36r_results/raw/abb3_alt_scrmsd.json'
ev={'outcome':'success','summary':'ABB3 onehot native-first evaluation: gate PASS within pre-frozen ABB3 tolerance; 23 PDBs; exact sequence echo; separate predictor value, no averaging with ABB2.',
 'artifacts':[{'path':p,'sha256':sha(PHASE+'/'+p)}],'endpoints':[ep('E3_consistency',0.6548,p)]}
open(PHASE+'/research/ev_EVAL_ABB3.json','w').write(json.dumps(ev,indent=2))
print('EVAL_ABB3',run(['validate','--stage','EVAL_ABB3','--evidence','research/ev_EVAL_ABB3.json']))
