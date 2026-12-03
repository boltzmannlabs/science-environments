import json, hashlib, subprocess
ROOT='/home/boltzmann10/new_agent_scienece_env/antibody_design/task_015_il36r_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z'
LED='/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py'
def sha(p): return hashlib.sha256(open(p,'rb').read()).hexdigest()
def run(a):
    r=subprocess.run(['python3',LED,'--root',ROOT]+a,capture_output=True,text=True)
    return r.returncode,(r.stdout+r.stderr).strip()
ev={'outcome':'success','summary':'Pinned inputs verified (hash match), CDR masks 1-based 26-33/51-58/97-108 asserted against 6u6u ATOM records; complex_hlr_6u6u.pdb rebuilt byte-identical to prior verified AntiBMPNN input (sha256 0c41871e). Frozen manifest and configs prepared before generation.',
 'artifacts':[{'path':p,'sha256':sha(ROOT+'/'+p)} for p in ['src/code/prep_complex_pdb.py','src/code/run_igdesign.py','src/inputs/complex_hlr_6u6u.pdb','research/stage_manifest_frozen.json']],
 'endpoints':[]}
open(ROOT+'/research/PREP_evidence.json','w').write(json.dumps(ev,indent=2))
print('PREP validate:',run(['validate','--stage','PREP','--evidence','research/PREP_evidence.json']))
# schedule the two independent 1-shot local GPU stages (GPU concurrency 1 -> serialized by lock)
print('schedule:',run(['schedule','--max-local','2','--cpu','8','--ram-mb','8000','--gpu-lock','/home/boltzmann10/MONOCLONAL_SUBAGENT/shared_gpu_stage.lock','--gpu-headroom-mb','2048','--ram-headroom-mb','2048']))
print('status stages:',run(['status'])[1][:400])
