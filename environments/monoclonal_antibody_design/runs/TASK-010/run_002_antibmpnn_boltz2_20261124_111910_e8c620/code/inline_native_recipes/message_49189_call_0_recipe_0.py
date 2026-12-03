import json, shutil, hashlib
root = '/home/boltzmann10/new_agent_scienece_env/antibody_design/task_010_chimera_epitope_conditioned_cdr_design/'
# Copy the two pinned source files into research/review/pinned/ and rewrite the record's artifact paths
import os
os.makedirs(root + 'research/review/pinned', exist_ok=True)
pairs = [
 ('/home/boltzmann10/new_agent_scienece_env/science-environments/environments/antibody_design/tasks/monoclonal_antibody_design/task_010_chimera_epitope_conditioned_cdr_design.md', 'pinned/task_definition.md'),
 ('/home/boltzmann10/new_agent_scienece_env/science-environments/environments/antibody_design/benchmark/monoclonal_antibody_design/task_010_chimera_epitope_conditioned_cdr_design/reference.md', 'pinned/benchmark_reference.md'),
]
rec_path = root + 'research/review/evidence_review_research_001.json'
d = json.load(open(rec_path))
for src, rel in pairs:
    dst = root + 'research/review/' + rel
    shutil.copy2(src, dst)
    h = hashlib.sha256(open(dst,'rb').read()).hexdigest()
    orig_h = None
    for a in d['artifacts']:
        if a['path'] == src:
            orig_h = a['sha256']; a['path'] = dst; a['sha256'] = h
    print(src.split('/')[-1], 'orig hash match:', orig_h == h)
json.dump(d, open(rec_path,'w'), indent=2, sort_keys=True)
print('record updated; note: canonical record hash changed — must re-record in ledger metadata')
newh = hashlib.sha256(open(rec_path,'rb').read()).hexdigest()
print('new record sha256:', newh)