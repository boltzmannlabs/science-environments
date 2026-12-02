import json
# assigned_pdbs: designed chains [H]; fixed: A all 1..93, H 1..~113 minus design?
fixed=json.loads(open('antibmpnn_artifacts/fixed_pdbs.jsonl').read())
name=list(fixed.keys())[0]
h=fixed[name]['H']
print('H fixed count:',len(h),'min',min(h),'max',max(h))
allpos=set(range(1,114))
missing=sorted(allpos-set(h))
print('H NOT fixed (designed) 1-based positions:',missing)
a=fixed[name]['A']
print('A fixed count:',len(a))
print('L in fixed?','L' in fixed[name])
