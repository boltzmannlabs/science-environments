import subprocess, json, hashlib, shutil, os
ROOT='/home/boltzmann10/new_agent_scienece_env/antibody_design/task_015_il36r_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z'
LED='/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py'
def sha(p): return hashlib.sha256(open(p,'rb').read()).hexdigest()
def run(a):
    r=subprocess.run(['python3',LED,'--root',ROOT]+a,capture_output=True,text=True); return r.returncode,(r.stdout+r.stderr).strip()
run(['reconcile'])
PY='/home/boltzmann10/anaconda3/bin/python'; env=os.environ.copy()
for k in ['PYTHONPATH','PYTHONHOME','VIRTUAL_ENV']: env.pop(k,None)
RAW=ROOT+'/results/il36r_results/raw'
# AAR for HCDR123 1-shot and best100
nat=json.dumps({'hcdr1':'GYSFTSSW','hcdr2':'INPGNVRT','hcdr3':'TVVFYGEPYFPY'})
for tag,budget,csv in [('hcdr123_1shot','1shot','hcdr123_1shot.csv'),('hcdr123_100','best100','hcdr123_100.csv')]:
    out=RAW+f'/{tag}_aar.json'
    r=subprocess.run([PY,ROOT+'/src/code/compute_aar.py','--csv',RAW+'/'+csv,'--native',nat,'--budget',budget,'--out',out],capture_output=True,text=True,env=env)
    print(tag,'rc',r.returncode, r.stdout.strip().splitlines()[-3:] if r.returncode==0 else r.stderr[-200:])
    if r.returncode==0:
        a=json.load(open(out))['per_cdr_aar']; print('  AAR',{k:round(v,4) for k,v in a.items() if not k.endswith('_all')})
# copy to declared output and validate
src=RAW+'/hcdr123_100.csv'; dst=RAW+'/hcdr123_100_R2.csv'; shutil.copyfile(src,dst); assert sha(src)==sha(dst)
plan=json.load(open(ROOT+'/research/plan.json')); ep=next(e for e in plan['endpoints'] if e['id']=='E2_native_recovery')
ev={'outcome':'success','summary':'Genuine IgDesign best-of-100 HCDR123 inference (100 samples, seed 0); per-CDR AAR computed with native retained in evaluator. Interface-path and co-tenant-OOM attempts retained in ledger; final attempt succeeded in verified idle GPU window.',
 'artifacts':[{'path':'results/il36r_results/raw/hcdr123_100_R2.csv','sha256':sha(dst)},{'path':'results/il36r_results/raw/hcdr123_100_aar.json','sha256':sha(RAW+'/hcdr123_100_aar.json')}],
 'endpoints':[{'id':'E2_native_recovery','status':'computed','value':json.load(open(RAW+'/hcdr123_100_aar.json'))['per_cdr_aar']['hcdr3'],
   'definition':ep['definition'],'control_id':ep['control_id'],'evidence_path':'results/il36r_results/raw/hcdr123_100_aar.json'}]}
open(ROOT+'/research/W2_100_R2_evidence.json','w').write(json.dumps(ev,indent=2))
print('validate:',run(['validate','--stage','W2_100_R2','--evidence','research/W2_100_R2_evidence.json']))
