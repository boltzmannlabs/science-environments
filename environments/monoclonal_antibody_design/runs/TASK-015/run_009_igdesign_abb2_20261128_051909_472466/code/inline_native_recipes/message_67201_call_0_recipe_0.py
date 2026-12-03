import json, subprocess, hashlib, sqlite3
ROOT='/home/boltzmann10/new_agent_scienece_env/antibody_design/task_015_il36r_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z'
LED='/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py'
def run(a):
    r=subprocess.run(['python3',LED,'--root',ROOT]+a,capture_output=True,text=True); return r.returncode,(r.stdout+r.stderr).strip()
run(['reconcile'])
# read current specs from ledger for the two failed stages
c=sqlite3.connect(ROOT+'/.execution/ledger.sqlite3')
for oldid,newid in [('W1_100','W1_100_R1'),('W2_100','W2_100_R1')]:
    row=c.execute('select spec from stages where id=?',(oldid,)).fetchone()
    s=json.loads(row[0]); s['id']=newid
    s['command']=['/home/boltzmann10/anaconda3/envs/igdesign/bin/python','src/code/run_igdesign.py','--config',s['parameters']['config']]
    s['outputs']=[{'path':o['path'].replace('.csv','_R1.csv')} for o in s['outputs']]
    s['parameters']=dict(s['parameters']); s['parameters']['repair']='distinct versioned output after launch-interface path defect; no model ran'
    p=ROOT+f'/research/replace_{newid}.json'; open(p,'w').write(json.dumps(s,indent=2))
    rc,msg=run(['replace-stage','--stage',oldid,'--file',p,'--reason','Same launch-interface path defect as 1-shot: scheduled argv pointed at code/run_igdesign.py instead of verified src/code/run_igdesign.py; failed rc2 before model load. Replacement preserves workflow/operation/inputs/dependencies/endpoints with distinct versioned output path.'])
    print('replace',oldid,rc,msg[:300])
