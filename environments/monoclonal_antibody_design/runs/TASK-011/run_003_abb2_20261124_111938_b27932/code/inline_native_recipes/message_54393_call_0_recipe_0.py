import json, hashlib, os
R='/home/boltzmann10/new_agent_scienece_env/antibody_design/task_011_il17a_igdesign_cdr_redesign'
def sha(p): return hashlib.sha256(open(p,'rb').read()).hexdigest()
# check the two direct-input stages needed for validate
print('6ppg', sha(R+'/inputs/6ppg.pdb'))
print('csv', sha(R+'/inputs/Afasevikumab-IL17A.csv'))
print('native_cdrs', sha(R+'/inputs/native_cdrs.json'))
# confirm panel/metrics/comparison all present with hashes already used
for p in ['results/raw/boltz2_panel.json','results/raw/boltz2_metrics.json','results/benchmark_comparison.csv']:
    print(p, sha(R+'/'+p))
