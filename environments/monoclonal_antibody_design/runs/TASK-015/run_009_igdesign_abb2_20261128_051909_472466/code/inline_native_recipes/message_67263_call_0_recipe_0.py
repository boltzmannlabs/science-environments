import subprocess, json, hashlib
ROOT='/home/boltzmann10/new_agent_scienece_env/antibody_design/task_015_il36r_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z'
PY='/home/boltzmann10/anaconda3/envs/igdesign/bin/python'
def sha(p): return hashlib.sha256(open(p,'rb').read()).hexdigest()
native_str=json.dumps({'hcdr3':'TVVFYGEPYFPY'})
for tag,budget,csv in [('hcdr3_1shot','1shot','hcdr3_1shot.csv'),('hcdr3_100','best100','hcdr3_100.csv')]:
    out=ROOT+f'/results/il36r_results/raw/{tag}_aar.json'
    r=subprocess.run([PY,ROOT+'/src/code/compute_aar.py','--csv',ROOT+'/results/il36r_results/raw/'+csv,'--native',native_str,'--budget',budget,'--out',out],capture_output=True,text=True)
    print(tag,'rc',r.returncode, r.stdout.strip()[-150:], r.stderr.strip()[-100:])
    if r.returncode==0: print('  AAR hcdr3 =',json.load(open(out))['per_cdr_aar']['hcdr3'])
