import json, os
root = '/home/boltzmann10/new_agent_scienece_env/antibody_design/task_010_chimera_epitope_conditioned_cdr_design/'
missing = []
for rec in ['antigen/antigen_research_001.json','tools/tool_scout_research_001.json','benchmark/benchmark_analyst_research_001.json','workflows/workflow_scientist_research_001.json','review/evidence_review_research_001.json']:
    d = json.load(open(root + 'research/' + rec))
    for a in d.get('artifacts', []):
        p = a['path']
        if not os.path.isfile(p):
            missing.append((rec.split('/')[0], p))
        else:
            # also verify sha matches record
            import hashlib
            h = hashlib.sha256(open(p,'rb').read()).hexdigest()
            if h != a.get('sha256'):
                missing.append((rec.split('/')[0], 'HASH-MISMATCH ' + p))
print('missing/mismatched:', len(missing))
for m in missing[:20]: print(m)