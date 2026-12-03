import json, hashlib, os
R='/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task4_subagent/task_004_lcat_reference_fab_cdrh3_reconstruction/alternatives_without_epitope_abgen_20261124/benchmark_recovery_20261126T050919Z'
def sha(p): return hashlib.sha256(open(p,'rb').read()).hexdigest()
print('=== recovery research files ===')
for fn,exp in [('antigen_tr4.json','c9dc3db8'),('scout_tr4.json','b4200e06'),('benchmark_tr4.json','dd436d21'),('workflow_tr4.json','1d658ff5'),('review_tr4.json','ee5a2860')]:
    p=R+'/research/'+fn
    print(fn, os.path.exists(p), sha(p)[:12] if os.path.exists(p) else '-', 'expected',exp)
print()
# read workflow findings for the concrete graph
w=json.load(open(R+'/research/workflow_tr4.json'))
print('workflow keys:',list(w.keys()))
