import sqlite3,json
db=sqlite3.connect('.execution/ledger.sqlite3');db.row_factory=sqlite3.Row
for rid in ['sa-1-b54008b4','sa-2-164c0eab','sa-1-a4ec29c2','sa-2-d1ae6ee6']:
    p=json.loads(db.execute('SELECT payload FROM returns WHERE run_id=?',(rid,)).fetchone()[0])
    def idf(p):
        return (p.get('worker'),p.get('phase'),sorted((a.get('path','').split('/')[-1],a.get('sha256')) for a in (p.get('artifacts') or [])))
    print(rid,'worker',p.get('worker'),'phase',p.get('phase'),'native',p.get('native_run_id'),'artifacts',len(p.get('artifacts') or []))
    print('   idf',idf(p)[2][:8])
