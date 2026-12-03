import json, os
root = '/home/boltzmann10/new_agent_scienece_env/antibody_design/task_010_chimera_epitope_conditioned_cdr_design/'
for rec in ['antigen/antigen_research_001.json','tools/tool_scout_research_001.json','benchmark/benchmark_analyst_research_001.json','workflows/workflow_scientist_research_001.json','review/evidence_review_research_001.json']:
    d = json.load(open(root + 'research/' + rec))
    # check child_returns of each leaf — do leaves have nested child_returns with record paths?
    cr = d.get('child_returns', [])
    if cr:
        for c in cr:
            p = c.get('record_path', '')
            print(rec.split('/')[0], '->', c.get('worker'), p, 'exists:', os.path.isfile(p) if p else 'NO PATH')
# Also check findings structure for artifact-like fields
d = json.load(open(root + 'research/review/evidence_review_research_001.json'))
print('review findings[0]:', json.dumps(d['findings'][0], indent=1)[:400])