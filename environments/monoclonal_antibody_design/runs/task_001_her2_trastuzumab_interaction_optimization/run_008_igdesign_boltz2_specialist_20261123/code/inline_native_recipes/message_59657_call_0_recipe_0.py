import sqlite3
for p in ['/home/boltzmann10/.sci/state.db','/home/boltzmann10/.sci/state.db-wal']:
    try:
        db=sqlite3.connect(f'file:{p}?mode=ro',uri=True)
        r=db.execute("SELECT length(content),content FROM messages WHERE id=41051").fetchone()
        print(p, r[0] if r else None, (r[1] or '')[:200] if r else '')
        db.close()
    except Exception as e: print(p,'err',str(e)[:100])
