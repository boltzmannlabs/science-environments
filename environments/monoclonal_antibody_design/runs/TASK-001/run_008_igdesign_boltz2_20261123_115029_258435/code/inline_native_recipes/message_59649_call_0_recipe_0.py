import sqlite3, json, re
for path in ['/home/boltzmann10/.sci/state-snapshots/20261125-065825-pre-update/state.db','/home/boltzmann10/.sci/state.db']:
    print('===',path)
    try:
        db=sqlite3.connect(f'file:{path}?mode=ro',uri=True)
        rows=db.execute("SELECT id,content FROM messages WHERE session_id='20261123_115939_efe0a8' AND role='tool' AND tool_name='delegate_task' AND length(content)>5000").fetchall()
        print('  long tool messages:',[(r[0],len(r[1] or ''),(r[1] or '')[:60]) for r in rows])
        db.close()
    except Exception as e: print('  err',e)
