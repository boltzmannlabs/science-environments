import json
for p in ['research/antigen_researcher/antigen_reaffirmation_closure_v1.json','pdl1_results/benchmark_reaffirmation_closure_v1.json','research/tool_scout_reaffirmation_closure_v1.json']:
    d=json.load(open(p)); f=d['findings'][0]
    print('===',p.split('/')[-1],'finding keys:',list(f.keys()))
    print('  sample:',{k:(str(v)[:70]) for k,v in f.items()})
