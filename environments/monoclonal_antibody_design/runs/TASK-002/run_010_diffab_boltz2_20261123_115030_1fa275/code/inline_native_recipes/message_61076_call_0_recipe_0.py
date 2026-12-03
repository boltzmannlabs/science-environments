import sqlite3, json
from pathlib import Path
db=sqlite3.connect('.execution/ledger.sqlite3')
# all relative path prefixes needed
paths=set()
for (ev,) in db.execute('SELECT evidence FROM stages WHERE superseded_by IS NULL'):
    for a in json.loads(ev).get('artifacts',[]): paths.add(a['path'])
for (p,) in db.execute('SELECT payload FROM returns'):
    for a in json.loads(p).get('artifacts',[]): paths.add(a['path'])
rel=sorted(p for p in paths if not p.startswith('/'))
print('relative path count:',len(rel))
prefixes=sorted({p.split('/')[0] for p in rel})
print('top-level prefixes:',prefixes)
# total size of those trees
import subprocess
for pre in prefixes:
    r=subprocess.run(['du','-sh',pre],capture_output=True,text=True)
    print(pre,r.stdout.strip())
