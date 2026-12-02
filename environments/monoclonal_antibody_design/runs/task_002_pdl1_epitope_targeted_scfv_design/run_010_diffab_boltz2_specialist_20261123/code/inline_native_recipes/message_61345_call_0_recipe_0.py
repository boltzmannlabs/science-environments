import sqlite3,json,hashlib
from pathlib import Path
db=sqlite3.connect('.execution/ledger.sqlite3')
# verify all active stage evidence artifacts still match their recorded hashes
bad=[]
for (ev,) in db.execute('SELECT evidence FROM stages WHERE superseded_by IS NULL'):
    for a in json.loads(ev).get('artifacts',[]):
        p=Path(a['path']); p=p if p.is_absolute() else Path.cwd()/p
        actual=hashlib.sha256(p.read_bytes()).hexdigest() if p.is_file() else 'MISSING'
        if actual!=a['sha256']: bad.append((str(p),a['sha256'][:10],actual[:10]))
print('active evidence artifacts with hash mismatch:',len(bad))
for b in bad[:10]: print('  ',b)
