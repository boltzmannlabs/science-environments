import hashlib, os, shutil, datetime
PHASE='/home/boltzmann10/new_agent_scienece_env/antibody_design/task_015_il36r_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z/alternatives_20261128T170632Z'
V3=PHASE+'/results/il36r_results_v3'; VB=PHASE+'/results/il36r_results_v3b'
def sha(p): return hashlib.sha256(open(p,'rb').read()).hexdigest()
ds=['designed_sequences.fasta','shortlist.csv','metrics.json','benchmark_comparison.csv','report.md']
# archive the five v3 files intact (they are frozen review inputs), then symlink canonical->v3b
arc=PHASE+'/research/before_v3b_alias_'+datetime.datetime.now(datetime.timezone.utc).strftime('%Y%m%dT%H%M%SZ')
os.makedirs(arc,exist_ok=True)
for d in ds:
    src=V3+'/'+d; shutil.copyfile(src,arc+'/'+d)
    assert sha(src)==sha(arc+'/'+d)
    os.remove(src)
    rel=os.path.relpath(VB+'/'+d, os.path.dirname(src))
    os.symlink(rel,src)
    print(d,'->',rel,'target exists',os.path.exists(src))
print('archive',arc)
