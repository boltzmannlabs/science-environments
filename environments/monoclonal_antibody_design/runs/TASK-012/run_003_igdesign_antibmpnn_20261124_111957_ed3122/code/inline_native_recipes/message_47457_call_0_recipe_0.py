import sqlite3, json
db=sqlite3.connect('file:/home/boltzmann10/.sci/state.db?mode=ro',uri=True); db.row_factory=sqlite3.Row
sid='20261124_143135_dc7ad9'
row=db.execute('select id,message_count,end_reason from sessions where id=?',(sid,)).fetchone()
print('session:',dict(row) if row else None)
rows=db.execute("select id,role,substr(content,1,150) c,tool_calls is not null and tool_calls!='' has_calls from messages where session_id=? order by id desc limit 6",(sid,)).fetchall()
for r in rows: print(r['id'],r['role'],r['has_calls'],'|',(r['c'] or '').replace('\n',' ')[:130])
