import sqlite3, json, re
HOME='/home/boltzmann10/.sci'
db=sqlite3.connect(f'file:{HOME}/state.db?mode=ro',uri=True)
sid='20261123_115939_efe0a8'
rows=db.execute("SELECT id, content, tool_name FROM messages WHERE session_id=? AND role='tool' AND tool_name='delegate_task'",(sid,)).fetchall()
for mid,c,tn in rows:
    print('--- msg',mid,'len',len(c or ''))
    print((c or '')[:300].replace('\n','\\n'))
