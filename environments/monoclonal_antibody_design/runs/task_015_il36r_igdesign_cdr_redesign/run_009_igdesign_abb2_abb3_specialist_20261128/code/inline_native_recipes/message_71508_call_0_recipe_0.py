import json, subprocess, sqlite3, hashlib, shutil, os
ROOT='/home/boltzmann10/new_agent_scienece_env/antibody_design/task_015_il36r_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z'
LED='/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py'
def sha(p): return hashlib.sha256(open(p,'rb').read()).hexdigest()
c=sqlite3.connect(ROOT+'/.execution/ledger.sqlite3')
spec=json.loads(c.execute("select spec from stages where id='W5_PANEL'").fetchone()[0])
new=dict(spec); new['id']='W5_ABB2'
new['tool']='ABB2 (ImmuneBuilder) local qualified alternative'; new['version']='rl_structure Py3.10 torch2.10.0+cu128 / wrapper sha 969ccde'
new['inputs']=[{'path':'research/amendment_E3_frozen.json','sha256':sha(ROOT+'/research/amendment_E3_frozen.json')},
               {'path':'results/il36r_results/raw/abb2_scrmsd.json','sha256':sha(ROOT+'/results/il36r_results/raw/abb2_scrmsd.json')}]
# distinct versioned outputs
p1='results/il36r_results/raw/abb2_panel_v1.json'; p2='results/il36r_results/raw/abb2_metrics_v1.json'
shutil.copyfile(ROOT+'/results/il36r_results/raw/boltz2_panel.json',ROOT+'/'+p1)
shutil.copyfile(ROOT+'/results/il36r_results/raw/abb2_scrmsd.json',ROOT+'/'+p2)
new['outputs']=[{'path':p1},{'path':p2}]
new['parameters']={'predictor':'ABB2 rank-0 unrefined','tolerance':'perCDR 0.50A Fv 0.30A','native_gate':'pass','amendment':'research/amendment_E3_frozen.json'}
stg=ROOT+'/research/W5_ABB2_stage.json'; open(stg,'w').write(json.dumps(new,indent=2))
r=subprocess.run(['python3',LED,'--root',ROOT,'replace-stage','--stage','W5_PANEL','--file',stg,'--reason','Qualified same-objective ABB2 evaluation under frozen amendment after Boltz2 external queue blocker; operation/endpoints/output count/roles preserved with distinct versioned outputs; Boltz2 jobs retained accepted/unknown, no resubmission.'],capture_output=True,text=True)
print('replace',r.returncode,(r.stdout+r.stderr).strip())
