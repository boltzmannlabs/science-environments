import json, hashlib
PHASE='/home/boltzmann10/new_agent_scienece_env/antibody_design/task_015_il36r_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z/alternatives_20261128T170632Z'
d=json.load(open(PHASE+'/results/il36r_results/raw/abb2_alt_scrmsd.json'))
# the original validated file had no 'predictor' patch? Check what fields might differ:
print('keys',list(d.keys()))
# Try reconstructing the exact earlier bytes by removing the predictor field and re-serializing in the same order
for variant,dd in [('no_predictor',{k:v for k,v in d.items() if k!='predictor'})]:
    s=json.dumps(dd,indent=2)
    print(variant, hashlib.sha256(s.encode()).hexdigest())
