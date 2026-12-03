import json, subprocess, hashlib
ROOT='/home/boltzmann10/new_agent_scienece_env/antibody_design/task_015_il36r_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z'
LED='/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py'
def sha(p): return hashlib.sha256(open(p,'rb').read()).hexdigest()
def run(a):
    r=subprocess.run(['python3',LED,'--root',ROOT]+a,capture_output=True,text=True)
    return r.returncode,(r.stdout+r.stderr).strip()
c=__import__('sqlite3').connect(ROOT+'/.execution/ledger.sqlite3')
plan=json.load(open(ROOT+'/research/plan.json'))
specs={s['id']:s for s in plan['stages']}
for oldid,newid in [('W1_1SHOT','W1_1SHOT_R1'),('W2_1SHOT','W2_1SHOT_R1')]:
    s=dict(specs[oldid]); s['id']=newid
    s['command']=['/home/boltzmann10/anaconda3/envs/igdesign/bin/python','src/code/run_igdesign.py','--config',s['parameters']['config']]
    s['outputs']=[{'path':o['path'].replace('.csv','_R1.csv')} for o in s['outputs']]
    s['parameters']=dict(s['parameters']); s['parameters']['repair']='distinct versioned output after launch-interface path defect; no model ran'
    p=ROOT+f'/research/replace_{newid}.json'; open(p,'w').write(json.dumps(s,indent=2))
    rc,msg=run(['replace-stage','--stage',oldid,'--file',p,'--reason','Launch-interface path defect: scheduled argv pointed at code/run_igdesign.py but verified driver is src/code/run_igdesign.py. Both attempts exited rc2 before model load (GPU idle, zero outputs). Replacement preserves workflow, operation, inputs, dependencies, endpoints and output roles with a distinct versioned output path.'])
    print('replace',oldid,'->',newid,rc,msg[:400])
