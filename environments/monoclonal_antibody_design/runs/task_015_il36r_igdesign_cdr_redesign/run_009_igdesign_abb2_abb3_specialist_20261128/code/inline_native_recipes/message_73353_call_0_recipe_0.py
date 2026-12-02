import json, hashlib, subprocess, sqlite3, os
ROOT='/home/boltzmann10/new_agent_scienece_env/antibody_design/task_015_il36r_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z'
PHASE=ROOT+'/alternatives_20261128T170632Z'
LED='/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py'
def sha(p): return hashlib.sha256(open(p,'rb').read()).hexdigest()
def run(a):
    r=subprocess.run(['python3',LED,'--root',PHASE]+a,capture_output=True,text=True); return r.returncode,(r.stdout+r.stderr).strip()
plan=json.load(open(PHASE+'/research/plan.json')); eps={e['id']:e for e in plan['endpoints']}
aar=json.load(open(PHASE+'/results/il36r_results/raw/e2_aar_numeric.json'))
val_a=round(aar['arms']['DESIGN_A']['joint']['max']['AAR'],4)
val_b=round(aar['arms']['DESIGN_B']['per_cdr']['hcdr3']['max']['AAR'],4)
print('numeric E2 A',val_a,'B',val_b)
c=sqlite3.connect(PHASE+'/.execution/ledger.sqlite3')
for old,new,val,path,extra in [
 ('DESIGN_A','DESIGN_A_R1',val_a,'results/il36r_results/raw/e2_aar_numeric.json','E4_selection'),
 ('DESIGN_B','DESIGN_B_R1',val_b,'results/il36r_results/raw/e2_aar_numeric.json','E1_validity')]:
    # archive old validated bytes then invalidate
    print('invalidate',old,run(['invalidate','--stage',old,'--reason','Substantive review finding FRV-E2-01: string value did not satisfy numeric E2 AAR; replace with computed per-CDR AAR from preserved outputs; no model rerun.']))
    s=json.loads(c.execute("select spec from stages where id=?",(old,)).fetchone()[0])
    ns=dict(s); ns['id']=new
    ns['parameters']=dict(s['parameters']); ns['parameters']['repair']='numeric E2 AAR from preserved generator outputs; no science rerun'
    p=PHASE+f'/research/replace_{new}.json'; open(p,'w').write(json.dumps(ns,indent=2))
    print('replace',run(['replace-stage','--stage',old,'--file',p,'--reason','Numeric E2 AAR correction per independent review; original design outputs preserved; versioned replacement stage.']))
    def ep(eid,v): return {'id':eid,'status':'computed','value':v,'definition':eps[eid]['definition'],'control_id':eps[eid]['control_id'],'evidence_path':path}
    eps_e=[ep('E2_recovery',val)]
    if extra=='E4_selection': eps_e.append(ep('E4_selection','CE/NLL ascending + diversity'))
    else: eps_e.append(ep('E1_validity','pass'))
    ev={'outcome':'success','summary':'Numeric per-CDR AAR computed from preserved outputs: matches/denominator per edited CDR, joint length-weighted over 28 editable positions; scope-labelled (reused-panel / best-of-24 / known-parent); native control excluded from winners.',
      'artifacts':[{'path':path,'sha256':sha(PHASE+'/'+path)}],'endpoints':eps_e}
    open(PHASE+f'/research/ev_{new}.json','w').write(json.dumps(ev,indent=2))
    print('validate',new,run(['validate','--stage',new,'--evidence',f'research/ev_{new}.json']))
