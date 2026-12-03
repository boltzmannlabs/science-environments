import json, hashlib, subprocess, shutil, os
ROOT='/home/boltzmann10/new_agent_scienece_env/antibody_design/task_015_il36r_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z'
PHASE=ROOT+'/alternatives_20261128T170632Z'; OUT=PHASE+'/results/il36r_results'
LED='/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py'
def sha(p): return hashlib.sha256(open(p,'rb').read()).hexdigest()
def run(a):
    r=subprocess.run(['python3',LED,'--root',PHASE]+a,capture_output=True,text=True); return r.returncode,(r.stdout+r.stderr).strip()
import sqlite3
c=sqlite3.connect(PHASE+'/.execution/ledger.sqlite3')
# EVAL_ABB2_R1
s=json.loads(c.execute("select spec from stages where id='EVAL_ABB2'").fetchone()[0])
ns=dict(s); ns['id']='EVAL_ABB2_R1'
src='results/il36r_results/raw/abb2_alt_scrmsd.json'; dst='results/il36r_results/raw/abb2_alt_scrmsd_R1.json'
shutil.copyfile(PHASE+'/'+src,PHASE+'/'+dst)
ns['outputs']=[{'path':dst}]
ns['parameters']=dict(s['parameters']); ns['parameters']['repair']='traceability-only versioned replacement after deterministic re-score; values unchanged'
p=PHASE+'/research/replace_EVAL_ABB2_R1.json'; open(p,'w').write(json.dumps(ns,indent=2))
print('replace',run(['replace-stage','--stage','EVAL_ABB2','--file',p,'--reason','Traceability-only: re-scored ABB2 artifact has identical numeric values; versioned copy registered; no science rerun.']))
plan=json.load(open(PHASE+'/research/plan.json')); ep3=next(e for e in plan['endpoints'] if e['id']=='E3_consistency')
ev={'outcome':'success','summary':'ABB2 native-first evaluation; deterministic re-score after label patch; numeric values identical to originally validated measurement; versioned artifact.',
 'artifacts':[{'path':dst,'sha256':sha(PHASE+'/'+dst)}],
 'endpoints':[{'id':'E3_consistency','status':'computed','value':0.4611,'definition':ep3['definition'],'control_id':ep3['control_id'],'evidence_path':dst}]}
open(PHASE+'/research/ev_EVAL_ABB2_R1.json','w').write(json.dumps(ev,indent=2))
print('validate',run(['validate','--stage','EVAL_ABB2_R1','--evidence','research/ev_EVAL_ABB2_R1.json']))
