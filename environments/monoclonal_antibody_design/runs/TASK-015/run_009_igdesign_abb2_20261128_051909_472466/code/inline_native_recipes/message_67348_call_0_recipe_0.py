import json, subprocess, sqlite3
ROOT='/home/boltzmann10/new_agent_scienece_env/antibody_design/task_015_il36r_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z'
LED='/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py'
def run(a):
    r=subprocess.run(['python3',LED,'--root',ROOT]+a,capture_output=True,text=True); return r.returncode,(r.stdout+r.stderr).strip()
c=sqlite3.connect(ROOT+'/.execution/ledger.sqlite3')
s=json.loads(c.execute("select spec from stages where id='W2_100'").fetchone()[0])
s['id']='W2_100_R1'; s['command']=['/home/boltzmann10/anaconda3/envs/igdesign/bin/python','src/code/run_igdesign.py','--config',s['parameters']['config']]
s['outputs']=[{'path':o['path'].replace('.csv','_R1.csv')} for o in s['outputs']]
s['parameters']=dict(s['parameters']); s['parameters']['repair']='distinct versioned output after launch-interface path defect; no model ran'
p=ROOT+'/research/replace_W2_100_R1.json'; open(p,'w').write(json.dumps(s,indent=2))
print('replace:',run(['replace-stage','--stage','W2_100','--file',p,'--reason','Same launch-interface path defect: scheduled argv code/run_igdesign.py vs verified src/code/run_igdesign.py; rc2 before model load. Replacement preserves science with distinct versioned output.']))
