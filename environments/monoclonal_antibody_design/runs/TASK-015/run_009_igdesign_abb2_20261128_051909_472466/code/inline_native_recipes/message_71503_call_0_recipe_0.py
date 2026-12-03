import json, subprocess, sqlite3, hashlib, shutil
ROOT='/home/boltzmann10/new_agent_scienece_env/antibody_design/task_015_il36r_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z'
LED='/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py'
def sha(p): return hashlib.sha256(open(p,'rb').read()).hexdigest()
c=sqlite3.connect(ROOT+'/.execution/ledger.sqlite3')
spec=json.loads(c.execute("select spec from stages where id='W5_PANEL'").fetchone()[0])
print('orig outputs',spec['outputs'])
new=dict(spec); new['id']='W5_ABB2'
new['tool']='ABB2 (ImmuneBuilder) local qualified alternative'; new['version']='rl_structure Py3.10 torch2.10.0+cu128 / wrapper sha 969ccde'
new['inputs']=[{'path':'results/il36r_results/raw/boltz2_panel.json','sha256':sha(ROOT+'/results/il36r_results/raw/boltz2_panel.json')},
               {'path':'research/amendment_E3_frozen.json','sha256':sha(ROOT+'/research/amendment_E3_frozen.json')}]
# keep 2 outputs in same order/roles; metrics path distinct versioned
new['outputs']=[{'path':'results/il36r_results/raw/boltz2_panel.json'},
                {'path':'results/il36r_results/raw/abb2_scrmsd.json'}]
new['parameters']={'predictor':'ABB2 rank-0 unrefined','tolerance':'perCDR 0.50A Fv 0.30A','native_gate':'pass','amendment':'research/amendment_E3_frozen.json'}
p=ROOT+'/research/W5_ABB2_stage.json'; open(p,'w').write(json.dumps(new,indent=2))
r=subprocess.run(['python3',LED,'--root',ROOT,'replace-stage','--stage','W5_PANEL','--file',p,'--reason','Qualified same-objective local ABB2 structural evaluation under frozen amendment after external Boltz2 queue blocker; operation/endpoints/output count preserved; Boltz2 jobs retained accepted/unknown, no resubmission.'],capture_output=True,text=True)
print('replace',r.returncode,(r.stdout+r.stderr).strip())
