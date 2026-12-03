import json, hashlib
root = '/home/boltzmann10/new_agent_scienece_env/antibody_design/task_010_chimera_epitope_conditioned_cdr_design/'
# The coordinator record and receipt reference the OLD review-record sha; update both to the new canonical hash
new_review_sha = hashlib.sha256(open(root + 'research/review/evidence_review_research_001.json','rb').read()).hexdigest()
for f in ['research/coordinator_research_001.json', 'research/coordinator_receipt_research_001.json']:
    p = root + f
    d = json.load(open(p))
    changed = False
    for c in d.get('child_returns', []):
        if c.get('worker') == 'monoclonal-evidence-reviewer-v2':
            if c['sha256'] != new_review_sha:
                c['sha256'] = new_review_sha; changed = True
    json.dump(d, open(p, 'w'), indent=2, sort_keys=True)
    print(f, 'changed:', changed)
print('coordinator record new sha:', hashlib.sha256(open(root + 'research/coordinator_research_001.json','rb').read()).hexdigest())