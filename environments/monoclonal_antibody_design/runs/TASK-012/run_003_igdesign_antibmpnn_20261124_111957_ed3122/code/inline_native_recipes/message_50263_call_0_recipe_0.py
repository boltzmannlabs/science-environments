import json
d=json.load(open('antibmpnn_artifacts/parsed_pdbs.jsonl')) if False else None
rows=[json.loads(l) for l in open('antibmpnn_artifacts/parsed_pdbs.jsonl')]
r=rows[0]
name=list(r.keys())[0]
import re
# structure: name -> {'H': {'seq':..., 'residue_numbers':[...]} ...}? print keys/shape
v=r[name]
print(type(v), list(v.keys())[:5] if isinstance(v,dict) else str(v)[:100])
if isinstance(v,dict):
    for ch in ('H','L','A'):
        if ch in v:
            vv=v[ch]
            print(ch, type(vv), (list(vv.keys()) if isinstance(vv,dict) else str(vv)[:60]))
            if isinstance(vv,dict):
                for k2 in list(vv.keys())[:6]:
                    x=vv[k2]
                    print('   ',k2,str(x)[:80])
