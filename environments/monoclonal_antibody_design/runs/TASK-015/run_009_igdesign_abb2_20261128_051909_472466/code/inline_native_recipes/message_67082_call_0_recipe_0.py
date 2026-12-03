import json, hashlib, subprocess, os
ROOT='/home/boltzmann10/new_agent_scienece_env/antibody_design/task_015_il36r_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z'
LED='/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py'
def sha(p): return hashlib.sha256(open(p,'rb').read()).hexdigest()
def run(a):
    r=subprocess.run(['python3',LED,'--root',ROOT]+a,capture_output=True,text=True); return r.returncode,(r.stdout+r.stderr).strip()
# Validate the two 1-shot stages (no required endpoints; artifact = real CSV)
for sid,csv in [('W1_1SHOT_R1','hcdr3_1shot.csv'),('W2_1SHOT_R1','hcdr123_1shot.csv')]:
    p='results/il36r_results/raw/'+csv
    ev={'outcome':'success','summary':f'Genuine IgDesign 1-shot inference; real designed CDR CSV produced (model loaded 16s, rc0).',
        'artifacts':[{'path':p,'sha256':sha(ROOT+'/'+p)}],'endpoints':[]}
    open(ROOT+f'/research/{sid}_evidence.json','w').write(json.dumps(ev,indent=2))
    print(sid,run(['validate','--stage',sid,'--evidence',f'research/{sid}_evidence.json']))
# check CSV contents
for csv in ['hcdr3_1shot.csv','hcdr123_1shot.csv']:
    print(csv, open(ROOT+'/results/il36r_results/raw/'+csv).read().strip()[:300])
