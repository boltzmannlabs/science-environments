import json, hashlib, shutil, subprocess
ROOT='/home/boltzmann10/new_agent_scienece_env/antibody_design/task_015_il36r_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z'
T16='/home/boltzmann10/new_agent_scienece_env/antibody_design/task_016_tslp_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z'
def sha(p): return hashlib.sha256(open(p,'rb').read()).hexdigest()
# Verify wrapper hash matches frozen amendment
w=T16+'/code/run_abb2_lib.py'; assert sha(w)=='969ccde79e425170f91555d5b1c6e9df8b1f6d926682e0ffdcce8ff25a45d5e9',sha(w)
shutil.copyfile(w,ROOT+'/src/code/run_abb2_lib.py')
# Stage Task15 sequences in the exact shape the wrapper expects (raw/selected_sequences_r1.json)
panel=json.load(open(ROOT+'/results/il36r_results/raw/boltz2_panel.json'))
seqs={p['member_id']:{'vh':p['vh'],'vl':p['vl']} for p in panel}
os.makedirs(ROOT+'/results/il36r_results/raw',exist_ok=True)
open(ROOT+'/results/il36r_results/raw/abb2_selected_sequences.json','w').write(json.dumps(seqs,indent=2))
print('wrapper staged',sha(ROOT+'/src/code/run_abb2_lib.py')[:12])
print('sequences staged',len(seqs))
# check ImmuneBuilder bundled weights
r=subprocess.run(['/home/boltzmann10/anaconda3/envs/rl_structure/bin/python','-c',
 "import ImmuneBuilder,os; p=os.path.dirname(ImmuneBuilder.__file__); print(p); import glob; print(glob.glob(p+'/**/*.*',recursive=True)[:20])"],capture_output=True,text=True)
print(r.stdout[:800],r.stderr[:200])
