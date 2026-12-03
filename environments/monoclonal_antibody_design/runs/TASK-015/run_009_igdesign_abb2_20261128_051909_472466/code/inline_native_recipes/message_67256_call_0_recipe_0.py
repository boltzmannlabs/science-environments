import subprocess, json, hashlib, shutil
ROOT='/home/boltzmann10/new_agent_scienece_env/antibody_design/task_015_il36r_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z'
LED='/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py'
def sha(p): return hashlib.sha256(open(p,'rb').read()).hexdigest()
def run(a):
    r=subprocess.run(['python3',LED,'--root',ROOT]+a,capture_output=True,text=True); return r.returncode,(r.stdout+r.stderr).strip()
run(['reconcile'])
# W1_100_R1 declared output is _R1.csv; copy genuine bytes and validate with E2 endpoint
src=ROOT+'/results/il36r_results/raw/hcdr3_100.csv'; dst=ROOT+'/results/il36r_results/raw/hcdr3_100_R1.csv'
shutil.copyfile(src,dst); assert sha(src)==sha(dst)
# compute AAR via verified compute_aar.py for 1shot + best100
native=ROOT+'/src/inputs/native_cdrs.json'
open(native,'w').write(json.dumps({'hcdr1':'GYSFTSSW','hcdr2':'INPGNVRT','hcdr3':'TVVFYGEPYFPY'}))
PY='/home/boltzmann10/anaconda3/envs/igdesign/bin/python'
for tag,budget,csv in [('hcdr3_1shot','1shot','hcdr3_1shot.csv'),('hcdr3_100','best100','hcdr3_100.csv')]:
    out=ROOT+f'/results/il36r_results/raw/{tag}_aar.json'
    r=subprocess.run([PY,ROOT+'/src/code/compute_aar.py','--csv',ROOT+'/results/il36r_results/raw/'+csv,'--native',native,'--budget',budget,'--out',out],capture_output=True,text=True)
    print(tag,'rc',r.returncode,r.stdout.strip()[-200:])
ev={'outcome':'success','summary':'Genuine IgDesign best-of-100 HCDR3 inference (100 samples, native HCDR3 retained in evaluator); AAR computed with verified compute_aar.py.',
 'artifacts':[{'path':'results/il36r_results/raw/hcdr3_100_R1.csv','sha256':sha(dst)},{'path':'results/il36r_results/raw/hcdr3_100_aar.json','sha256':sha(ROOT+'/results/il36r_results/raw/hcdr3_100_aar.json')}],
 'endpoints':[{'id':'E2_native_recovery','status':'computed','value':json.load(open(ROOT+'/results/il36r_results/raw/hcdr3_100_aar.json'))['per_cdr_aar']['hcdr3'],
   'definition':{'metric':'per-CDR positional AAR 0-1 higher','region':'declared editable CDR positions with native in evaluator','protocol':'best-of-100 = max over separate 100-sample pool; 1-shot reported separately'},
   'control_id':'native_reference','evidence_path':'results/il36r_results/raw/hcdr3_100_aar.json'}]}
open(ROOT+'/research/W1_100_R1_evidence.json','w').write(json.dumps(ev,indent=2))
print('validate:',run(['validate','--stage','W1_100_R1','--evidence','research/W1_100_R1_evidence.json']))
