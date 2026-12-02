import sqlite3, json
db=sqlite3.connect('.execution/ledger.sqlite3'); db.row_factory=sqlite3.Row
print('=== meta keys ===',[r[0] for r in db.execute('SELECT key FROM meta')])
print('=== returns ===')
for r in db.execute('SELECT run_id,payload FROM returns ORDER BY run_id'):
    p=json.loads(r['payload'])
    print(' ',r['run_id'],'| worker',p.get('worker'),'| phase',p.get('phase'),'| native in payload',p.get('native_run_id'))
print('=== stages (active) ===')
for r in db.execute("SELECT id,state,superseded_by,evidence FROM stages WHERE superseded_by IS NULL ORDER BY id"):
    ev=r['evidence']; print(' ',r['id'],r['state'],'evidence_len',len(ev or ''),'has endpoints?', 'endpoints' in (ev or ''))
print('=== findings decisions count ===',db.execute('SELECT count(*) FROM findings').fetchone()[0])
print('=== review phase/native ===',json.loads(db.execute("SELECT value FROM meta WHERE key='review'").fetchone()[0]).get('native_run_id'))
