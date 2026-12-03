import sqlite3
db=sqlite3.connect('.execution/ledger.sqlite3')
for rid in ['sa-0-b4dae9d9','sa-1-b54008b4','sa-2-164c0eab','task2_subagent_research_20261123','sa-1-a4ec29c2','sa-2-d1ae6ee6']:
    n=db.execute('SELECT count(*) FROM returns WHERE run_id=?',(rid,)).fetchone()[0]
    print(rid,'ledger row count:',n)
print('=== migrate-return-key full impl tail ===')
