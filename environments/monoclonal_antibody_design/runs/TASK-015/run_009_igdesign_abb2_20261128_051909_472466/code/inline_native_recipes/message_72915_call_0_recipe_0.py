import json, shutil, hashlib, os
ROOT='/home/boltzmann10/new_agent_scienece_env/antibody_design/task_015_il36r_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z'
PHASE=ROOT+'/alternatives_20261128T170632Z'
# stage ABB2 wrapper (hash verified) and evaluator
shutil.copyfile(ROOT+'/src/code/run_abb2_lib.py',PHASE+'/src/code/run_abb2_lib.py')
assert hashlib.sha256(open(PHASE+'/src/code/run_abb2_lib.py','rb').read()).hexdigest()=='969ccde79e425170f91555d5b1c6e9df8b1f6d926682e0ffdcce8ff25a45d5e9'
panel=json.load(open(PHASE+'/results/il36r_results/raw/alt_panel.json'))
seqs={p['member_id']:{'vh':p['vh'],'vl':p['vl']} for p in panel}
os.makedirs(PHASE+'/raw',exist_ok=True); os.makedirs(PHASE+'/raw/structures',exist_ok=True)
json.dump(seqs,open(PHASE+'/raw/selected_sequences_r1.json','w'),indent=2)
json.dump(seqs,open(PHASE+'/results/il36r_results/raw/abb2_selected_sequences.json','w'),indent=2)
# phase evaluator: copy and adjust ROOT depth + paths
src=open(ROOT+'/src/code/eval_abb2_scrmsd.py').read()
src=src.replace('ROOT = Path(__file__).resolve().parent.parent.parent   # code/ -> src/ -> run root',
                'ROOT = Path(__file__).resolve().parent.parent   # code/ -> phase root')
src=src.replace("ROOT/'src/inputs/6u6u.pdb'","ROOT/'src/inputs/6u6u.pdb'")
src=src.replace("ROOT/'research/amendment_E3_frozen.json'","ROOT/'research/amendment_E3_frozen.json'")
src=src.replace("ROOT/'results/il36r_results/raw/boltz2_panel.json'","ROOT/'results/il36r_results/raw/alt_panel.json'")
src=src.replace("ROOT/'results/il36r_results/raw/abb2_scrmsd.json'","ROOT/'results/il36r_results/raw/abb2_alt_scrmsd.json'")
open(PHASE+'/src/code/eval_abb2_scrmsd.py','w').write(src)
# phase amendment (copy of prior frozen protocol, phase-labelled)
amd=json.load(open(ROOT+'/research/amendment_E3_frozen.json'))
amd['phase']='alternatives_20261128T170632Z'; amd['lineage']='prior amendment protocol reused unchanged; native band pre-frozen'
json.dump(amd,open(PHASE+'/research/amendment_E3_frozen.json','w'),indent=2)
print('staged evaluator, wrapper, sequences',len(seqs))
