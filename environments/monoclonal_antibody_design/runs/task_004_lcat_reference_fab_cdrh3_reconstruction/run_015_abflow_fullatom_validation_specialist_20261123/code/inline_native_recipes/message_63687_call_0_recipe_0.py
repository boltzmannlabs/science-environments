import json, hashlib
R='/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task4_subagent/task_004_lcat_reference_fab_cdrh3_reconstruction/alternatives_without_epitope_abgen_20261124/benchmark_recovery_20261126T050919Z'
def sha(p): return hashlib.sha256(open(p,'rb').read()).hexdigest()
p=json.load(open(R+'/execution/plan_final.json'))
for s in p['stages']:
    for side in ('inputs','outputs'):
        for a in s[side]:
            if 'sha256' not in a: a['sha256']=sha(R+'/'+a['path'])
json.dump(p,open(R+'/execution/plan_final.json','w'),indent=1)
print('ok')
