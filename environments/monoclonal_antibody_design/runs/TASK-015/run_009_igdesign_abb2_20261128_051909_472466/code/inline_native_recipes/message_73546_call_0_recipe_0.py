import json, hashlib, os
PHASE='/home/boltzmann10/new_agent_scienece_env/antibody_design/task_015_il36r_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z/alternatives_20261128T170632Z'
V3=PHASE+'/results/il36r_results_v3'
def sha(p): return hashlib.sha256(open(p,'rb').read()).hexdigest()
arc=[d for d in os.listdir(PHASE+'/research') if d.startswith('before_v3b_alias_')][0]
manifest=json.load(open(PHASE+'/research/result_manifest_v3.json'))
# restore authentic v3 bytes over the symlinks (remove symlink, write original bytes from archive)
for d,meta in manifest['deliverables'].items():
    name=d.split('/')[-1]; src=PHASE+'/research/'+arc+'/'+name; dst=V3+'/'+name
    if os.path.islink(dst): os.remove(dst)
    with open(dst,'wb') as f: f.write(open(src,'rb').read())
    assert sha(dst)==meta['sha256'], name
print('authentic v3 bytes restored; manifest hashes all match')
print('v3b bundle unaffected:',sha(PHASE+'/results/il36r_results_v3b/metrics.json')[:12])
