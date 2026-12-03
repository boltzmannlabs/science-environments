import sqlite3
db=sqlite3.connect('file:/home/boltzmann10/.sci/state.db?mode=ro',uri=True); db.row_factory=sqlite3.Row
sid='20261124_143135_dc7ad9'
r=db.execute('select message_count,end_reason from sessions where id=?',(sid,)).fetchone()
print('msgs:',r['message_count'],'end:',r['end_reason'])
for row in db.execute("select id,role,substr(coalesce(content,''),1,200) c, length(coalesce(tool_calls,'')) tcl from messages where session_id=? order by id desc limit 5",(sid,)):
    print(row['id'],row['role'],'tcl=',row['tcl'],'|',(row['c'] or '').replace('\n',' ')[:170])
