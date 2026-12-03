import json
root = '/home/boltzmann10/new_agent_scienece_env/antibody_design/task_010_chimera_epitope_conditioned_cdr_design/'
for rec in ['antigen/antigen_research_001.json','tools/tool_scout_research_001.json','benchmark/benchmark_analyst_research_001.json','workflows/workflow_scientist_research_001.json','review/evidence_review_research_001.json']:
    d = json.load(open(root + 'research/' + rec))
    print('='*20, d['worker'])
    for f in d['findings']:
        fid = f.get('finding_id','?')
        sev = f.get('severity','info')
        claim = f['claim'][:180].replace('\n',' ')
        print(f"[{fid}|{sev}] {claim}")
