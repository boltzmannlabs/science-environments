import sqlite3, json, sys
sys.path.insert(0,'/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime')
import ledger as L
db=sqlite3.connect('.execution/ledger.sqlite3'); db.row_factory=sqlite3.Row
print('=== all returns rows (run_id | worker | phase | payload sha) ===')
for r in db.execute('SELECT run_id,worker,phase,payload,sha256 FROM returns ORDER BY run_id'):
    p=json.loads(r['payload'])
    ident=L.identity(p) if hasattr(L,'identity') else '?'
    print(f"  {r['run_id']:40} | {r['worker']:32} | {r['phase']:9} | dbsha={r['sha256'][:12]} identmatch={r['sha256']==ident}")
    print('     payload.run_id=',p.get('run_id'),'| native_run_id=',p.get('native_run_id'),'| artifacts=',[ (a.get('path','').split('/')[-1],a.get('sha256','')[:10]) for a in (p.get('artifacts') or [])][:6])
