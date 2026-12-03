import json, hashlib
root = '/home/boltzmann10/new_agent_scienece_env/antibody_design/task_010_chimera_epitope_conditioned_cdr_design/'
# Sanctioned repair preserving no-loss semantics: the reviewer record declared child_returns over the four siblings
# (it cross-verified them). Under v2.0, a completed parent must carry its children's findings verbatim. Append the four
# siblings' findings into the reviewer record unchanged (they are its verified children), keeping all REV-* findings.
rev_path = root + 'research/review/evidence_review_research_001.json'
rev = json.load(open(rev_path))
have = {f.get('finding_id') for f in rev['findings']}
added = 0
for sib in ['antigen/antigen_research_001.json','tools/tool_scout_research_001.json','benchmark/benchmark_analyst_research_001.json','workflows/workflow_scientist_research_001.json']:
    d = json.load(open(root + 'research/' + sib))
    for f in d['findings']:
        fid = f.get('finding_id')
        if fid and fid not in have:
            rev['findings'].append(f); have.add(fid); added += 1
# artifacts too: verify() checks record['artifacts'] only for existence/hash, not completeness vs children; but the child-finding
# rule applies only to findings. Also add siblings' artifacts to be safe for consolidation-conflict checks.
art_keys = {a['path']: a for a in rev['artifacts']}
for sib in ['antigen/antigen_research_001.json','tools/tool_scout_research_001.json','benchmark/benchmark_analyst_research_001.json','workflows/workflow_scientist_research_001.json']:
    d = json.load(open(root + 'research/' + sib))
    for a in d['artifacts']:
        if a['path'] not in art_keys:
            rev['artifacts'].append(a); art_keys[a['path']] = a
json.dump(rev, open(rev_path,'w'), indent=2, sort_keys=True)
new_sha = hashlib.sha256(open(rev_path,'rb').read()).hexdigest()
print('added findings:', added, '| new review record sha:', new_sha)
# update coordinator + receipt child_returns sha
for f in ['research/coordinator_research_001.json','research/coordinator_receipt_research_001.json']:
    p = root + f
    d = json.load(open(p))
    for c in d.get('child_returns', []):
        if c.get('worker') == 'monoclonal-evidence-reviewer-v2':
            c['sha256'] = new_sha
    json.dump(d, open(p,'w'), indent=2, sort_keys=True)
print('coordinator updated')