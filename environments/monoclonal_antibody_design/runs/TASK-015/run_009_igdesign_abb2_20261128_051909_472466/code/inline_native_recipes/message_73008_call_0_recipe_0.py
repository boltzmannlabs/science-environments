PHASE='/home/boltzmann10/new_agent_scienece_env/antibody_design/task_015_il36r_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z/alternatives_20261128T170632Z'
import shutil, json, hashlib
# ABB2 result was overwritten by ABB3! Need to recover: re-score ABB2 (structures intact, no new prediction)
p=PHASE+'/src/code/eval_abb3_scrmsd.py'; s=open(p).read()
s=s.replace("open(ROOT/'results/il36r_results/raw/abb2_alt_scrmsd.json','w')","open(ROOT/'results/il36r_results/raw/abb3_alt_scrmsd.json','w')")
open(p,'w').write(s)
print('ABB3 scorer output path fixed')
# check current ABB2 file content is actually ABB3
d=json.load(open(PHASE+'/results/il36r_results/raw/abb2_alt_scrmsd.json'))
print('current file predictor:',d.get('predictor'))
