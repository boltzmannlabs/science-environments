import json, hashlib, os
R='/home/boltzmann10/new_agent_scienece_env/antibody_design/task_011_il17a_igdesign_cdr_redesign'
def sha(p): return hashlib.sha256(open(p,'rb').read()).hexdigest()
panel=sha(R+'/results/raw/boltz2_panel.json')
metrics=sha(R+'/results/raw/boltz2_metrics.json')
cmp=sha(R+'/results/benchmark_comparison.csv')
print('panel',panel,'\nmetrics',metrics,'\ncmp',cmp)
print('structures',len(os.listdir(R+'/results/structures')), 'all readable:', all(os.path.getsize(R+'/results/structures/'+f)>0 for f in os.listdir(R+'/results/structures')))
print('boltz2_jobs.json exists?', os.path.exists(R+'/results/raw/boltz2_jobs.json'))
print('download links:', os.path.exists(R+'/results/raw/boltz2_download_links.json'))
