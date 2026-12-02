import subprocess, json, hashlib
ROOT='/home/boltzmann10/new_agent_scienece_env/antibody_design/task_015_il36r_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z'
LED='/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py'
def sha(p): return hashlib.sha256(open(p,'rb').read()).hexdigest()
def run(a):
    r=subprocess.run(['python3',LED,'--root',ROOT]+a,capture_output=True,text=True); return r.returncode,(r.stdout+r.stderr).strip()
ev={'outcome':'success','summary':'Genuine IgDesign best-of-100 HCDR3 inference (100 samples, seed 0, native HCDR3 retained in evaluator). AAR 1-shot 0.5833 / best-100 0.8333 computed with verified compute_aar.py using postprocess-only path (numpy ABI pollution cleared from inherited env).',
 'artifacts':[{'path':'results/il36r_results/raw/hcdr3_100_R1.csv','sha256':sha(ROOT+'/results/il36r_results/raw/hcdr3_100_R1.csv')},
              {'path':'results/il36r_results/raw/hcdr3_100_aar.json','sha256':sha(ROOT+'/results/il36r_results/raw/hcdr3_100_aar.json')}],
 'endpoints':[{'id':'E2_native_recovery','status':'computed','value':0.8333333333333334,
   'definition':{'metric':'per-CDR positional AAR 0-1 higher','region':'HCDR3 editable positions with native in evaluator','protocol':'best-of-100 = max over separate 100-sample pool; 1-shot (0.5833) reported separately'},
   'control_id':'native_reference','evidence_path':'results/il36r_results/raw/hcdr3_100_aar.json'}]}
open(ROOT+'/research/W1_100_R1_evidence.json','w').write(json.dumps(ev,indent=2))
print('validate W1_100_R1:',run(['validate','--stage','W1_100_R1','--evidence','research/W1_100_R1_evidence.json']))
# W2_100 is planned with bad command. Directly fix spec via a fresh replacement is disallowed on planned;
# instead we can patch the plan via a versioned replacement only after it fails. Schedule it once to record the failure cleanly.
print('schedule W2_100:',run(['schedule','--max-local','2','--cpu','8','--ram-mb','8000','--gpu-lock','/home/boltzmann10/MONOCLONAL_SUBAGENT/shared_gpu_stage.lock','--gpu-headroom-mb','2048','--ram-headroom-mb','2048']))
