import json, hashlib, os, shutil
R='/home/boltzmann10/new_agent_scienece_env/antibody_design/task_011_il17a_igdesign_cdr_redesign'
# create per-file manifest copies under a directory slot so validate's output check can use file artifacts
D=R+'/results/structures_v2'
os.makedirs(D, exist_ok=True)
for f in os.listdir(R+'/results/structures'):
    shutil.copyfile(R+'/results/structures/'+f, D+'/'+f)
print('copied PDBs:', len(os.listdir(D)))
def sha(p): return hashlib.sha256(open(p,'rb').read()).hexdigest()
arts={
 'panel_v2':('results/raw/boltz2_panel_v2.json',sha(R+'/results/raw/boltz2_panel_v2.json')),
 'jobs_v2':('results/raw/boltz2_jobs_v2.json',sha(R+'/results/raw/boltz2_jobs_v2.json')),
 'struct_manifest_v2':('results/raw/boltz2_structures_manifest_v2.json',sha(R+'/results/raw/boltz2_structures_manifest_v2.json')),
 'metrics_v2':('results/raw/boltz2_metrics_v2.json',sha(R+'/results/raw/boltz2_metrics_v2.json')),
 'cmp_v2':('results/benchmark_comparison_v2.csv',sha(R+'/results/benchmark_comparison_v2.csv')),
}
for k,(p,h) in arts.items(): print(k,p,h)
print('struct files:', {f:sha(D+'/'+f) for f in sorted(os.listdir(D))})
