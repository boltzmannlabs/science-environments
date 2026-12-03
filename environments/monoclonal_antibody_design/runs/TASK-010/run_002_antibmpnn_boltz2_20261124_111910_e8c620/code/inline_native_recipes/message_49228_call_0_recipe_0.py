import json, hashlib
root = '/home/boltzmann10/new_agent_scienece_env/antibody_design/task_010_chimera_epitope_conditioned_cdr_design/'
# Revert the reviewer-record expansion: the aggregate union hits ANT-001 twice (once from antigen child_return, once from review child_return).
# Correct minimal structure: reviewer record should NOT duplicate sibling findings (they're not its children in the coordinator's receipt);
# instead REMOVE the sibling child_returns from the reviewer record? No - they document its cross-verification. But v2 verify demands parent
# carries child findings. The cleanest sanctioned structure: reviewer record keeps only REV-* findings and drops the four sibling child_returns
# (its REV-001 finding already documents the cross-verification with hashes). Restore then edit.
import shutil
# rebuild review record from scratch: original had 10 REV findings + artifacts incl. the two now-pinned paths
rev_path = root + 'research/review/evidence_review_research_001.json'
rev = json.load(open(rev_path))
# drop sibling findings (keep REV-*), drop sibling child_returns, keep artifacts (they include pinned + sibling artifacts? original had 30 artifacts incl siblings')
rev['findings'] = [f for f in rev['findings'] if str(f.get('finding_id','')).startswith('REV-')]
rev['child_returns'] = [c for c in rev.get('child_returns', []) if c.get('worker') == 'monoclonal-evidence-reviewer-v2']
# artifacts: original record listed sibling record paths among its 30 artifacts — that's fine (plain artifact entries, no recursion)
json.dump(rev, open(rev_path,'w'), indent=2, sort_keys=True)
new_sha = hashlib.sha256(open(rev_path,'rb').read()).hexdigest()
print('REV findings:', len(rev['findings']), '| child_returns now:', rev['child_returns'], '| artifacts:', len(rev['artifacts']), '| sha:', new_sha)
for f in ['research/coordinator_research_001.json','research/coordinator_receipt_research_001.json']:
    p = root + f
    d = json.load(open(p))
    for c in d.get('child_returns', []):
        if c.get('worker') == 'monoclonal-evidence-reviewer-v2':
            c['sha256'] = new_sha
    json.dump(d, open(p,'w'), indent=2, sort_keys=True)
print('updated coordinator records')