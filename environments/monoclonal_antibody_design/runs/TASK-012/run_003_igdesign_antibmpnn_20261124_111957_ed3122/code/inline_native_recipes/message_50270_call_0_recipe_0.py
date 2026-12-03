import json
rows=[json.loads(l) for l in open('antibmpnn_artifacts/parsed_pdbs.jsonl')]
print('n jsonl rows:',len(rows))
r=rows[0]
# top-level keys
for k,v in list(r.items())[:6]:
    print(k, type(v).__name__, str(v)[:70])
# maybe row per chain
if len(rows)>1:
    for r in rows[:4]:
        print({k:str(v)[:40] for k,v in r.items() if k!='seq'})
        if 'seq' in r: print('  seq len',len(r['seq']),r['seq'][:30])
