import json, hashlib, subprocess, shutil
ROOT='/home/boltzmann10/new_agent_scienece_env/antibody_design/task_015_il36r_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z'
LED='/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py'
def sha(p): return hashlib.sha256(open(p,'rb').read()).hexdigest()
def run(a):
    r=subprocess.run(['python3',LED,'--root',ROOT]+a,capture_output=True,text=True); return r.returncode,(r.stdout+r.stderr).strip()
for sid,src,dst in [('W1_1SHOT_R1','hcdr3_1shot.csv','hcdr3_1shot_R1.csv'),('W2_1SHOT_R1','hcdr123_1shot.csv','hcdr123_1shot_R1.csv')]:
    a=ROOT+'/results/il36r_results/raw/'+src; b=ROOT+'/results/il36r_results/raw/'+dst
    shutil.copyfile(a,b); assert sha(a)==sha(b)
    p='results/il36r_results/raw/'+dst
    ev={'outcome':'success','summary':'Genuine IgDesign 1-shot inference (model loaded 16s, rc0); byte-identical copy to replacement-declared versioned output path.',
        'artifacts':[{'path':p,'sha256':sha(b)}],'endpoints':[]}
    open(ROOT+f'/research/{sid}_evidence.json','w').write(json.dumps(ev,indent=2))
    print(sid,run(['validate','--stage',sid,'--evidence',f'research/{sid}_evidence.json']))
