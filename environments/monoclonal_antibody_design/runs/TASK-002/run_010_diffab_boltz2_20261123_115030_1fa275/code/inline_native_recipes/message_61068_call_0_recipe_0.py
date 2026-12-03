import sqlite3, json
from pathlib import Path
db=sqlite3.connect('.execution/ledger.sqlite3')
paths=set()
for (ev,) in db.execute('SELECT evidence FROM stages WHERE superseded_by IS NULL'):
    for a in json.loads(ev).get('artifacts',[]): paths.add(a['path'])
for (p,) in db.execute('SELECT payload FROM returns'):
    for a in json.loads(p).get('artifacts',[]): paths.add(a['path'])
print('total paths:',len(paths))
missing=[p for p in paths if not (Path.cwd()/p).is_file()]
print('missing at root:',len(missing))
for p in sorted(paths)[:40]:
    full=Path.cwd()/p
    print(('OK ' if full.is_file() else 'MISS'),p)
