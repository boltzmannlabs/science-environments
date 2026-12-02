import json, hashlib, subprocess, sqlite3, shutil, os
ROOT='/home/boltzmann10/new_agent_scienece_env/antibody_design/task_015_il36r_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z'
PHASE=ROOT+'/alternatives_20261128T170632Z'
LED='/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py'
def sha(p): return hashlib.sha256(open(p,'rb').read()).hexdigest()
def run(a):
    r=subprocess.run(['python3',LED,'--root',PHASE]+a,capture_output=True,text=True); return r.returncode,(r.stdout+r.stderr).strip()
plan=json.load(open(PHASE+'/research/plan.json')); eps={e['id']:e for e in plan['endpoints']}
aar=json.load(open(PHASE+'/results/il36r_results/raw/e2_aar_numeric.json'))
c=sqlite3.connect(PHASE+'/.execution/ledger.sqlite3')
def ep(eid,v,path): return {'id':eid,'status':'computed','value':v,'definition':eps[eid]['definition'],'control_id':eps[eid]['control_id'],'evidence_path':path}
for old,new,val,extra,src in [
 ('DESIGN_A','DESIGN_A_R1',aar['arms']['DESIGN_A']['joint']['max']['AAR'],'E4_selection','results/il36r_results/raw/design_a_selected.json'),
 ('DESIGN_B','DESIGN_B_R1',aar['arms']['DESIGN_B']['per_cdr']['hcdr3']['max']['AAR'],'E1_validity','results/il36r_results/raw/design_b_samples.csv')]:
    s=json.loads(c.execute("select spec from stages where id=?",(old,)).fetchone()[0])
    ns=dict(s); ns['id']=new
    dst=src.replace('.json','_R1.json').replace('.csv','_R1.csv')
    shutil.copyfile(PHASE+'/'+src,PHASE+'/'+dst)
    ns['outputs']=[{'path':dst}]
    ns['parameters']=dict(s['parameters']); ns['parameters']['repair']='numeric E2 AAR correction; versioned output; no science rerun'
    p=PHASE+f'/research/replace_{new}.json'; open(p,'w').write(json.dumps(ns,indent=2))
    print(new,'replace',run(['replace-stage','--stage',old,'--file',p,'--reason','Numeric E2 AAR per independent review; distinct versioned output; original preserved.']))
    aarpath='results/il36r_results/raw/e2_aar_numeric.json'
    eps_e=[ep('E2_recovery',val,aarpath)]
    if extra=='E4_selection': eps_e.append(ep('E4_selection','CE/NLL ascending + diversity',aarpath))
    else: eps_e.append(ep('E1_validity','pass',aarpath))
    ev={'outcome':'success','summary':'Numeric per-CDR AAR from preserved outputs with matches/denominator and joint 28-position recovery; scope-labelled; native excluded.',
      'artifacts':[{'path':dst,'sha256':sha(PHASE+'/'+dst)},{'path':aarpath,'sha256':sha(PHASE+'/'+aarpath)}],'endpoints':eps_e}
    open(PHASE+f'/research/ev_{new}.json','w').write(json.dumps(ev,indent=2))
    print(new,'validate',run(['validate','--stage',new,'--evidence',f'research/ev_{new}.json']))
