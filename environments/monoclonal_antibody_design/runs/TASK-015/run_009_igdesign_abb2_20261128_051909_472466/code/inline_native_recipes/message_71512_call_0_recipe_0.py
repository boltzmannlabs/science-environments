import json, subprocess, hashlib
ROOT='/home/boltzmann10/new_agent_scienece_env/antibody_design/task_015_il36r_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z'
LED='/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py'
def sha(p): return hashlib.sha256(open(p,'rb').read()).hexdigest()
ev=json.load(open(ROOT+'/research/W5_ABB2_evidence.json'))
ev['artifacts'].insert(0,{'path':'results/il36r_results/raw/abb2_panel_v1.json','sha256':sha(ROOT+'/results/il36r_results/raw/abb2_panel_v1.json')})
open(ROOT+'/research/W5_ABB2_evidence.json','w').write(json.dumps(ev,indent=2))
r=subprocess.run(['python3',LED,'--root',ROOT,'validate','--stage','W5_ABB2','--evidence','research/W5_ABB2_evidence.json'],capture_output=True,text=True)
print('validate',r.returncode,(r.stdout+r.stderr).strip())
