import json, hashlib
from pathlib import Path
ROOT=Path('.')
p='plan_run001_v1.json'
plan=json.load(open(p))
def sha(rel): return hashlib.sha256((ROOT/rel).read_bytes()).hexdigest()
PDB='inputs/5ngv.pdb'; CSV='inputs/Bimagrumab-ACVR2B.csv'
for s in plan['stages']:
    for a in s['inputs']:
        if a['path'] in (PDB,CSV) and a.get('from_stage'):
            a.pop('from_stage')
            a['sha256']=sha(a['path'])
json.dump(plan,open(p,'w'),indent=1)
print('plain-inputs fixed')
