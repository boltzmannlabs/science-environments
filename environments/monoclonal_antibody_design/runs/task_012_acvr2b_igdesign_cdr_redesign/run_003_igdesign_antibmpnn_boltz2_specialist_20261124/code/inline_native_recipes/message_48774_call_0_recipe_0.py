import sqlite3
db=sqlite3.connect('file:/home/boltzmann10/.sci/state.db?mode=ro',uri=True); db.row_factory=sqlite3.Row
r=db.execute("select message_count,end_reason from sessions where id='20261124_143135_dc7ad9'").fetchone()
print('vehicle msgs:',r['message_count'],'end:',r['end_reason'])
for row in db.execute("select id,role,substr(coalesce(content,''),1,200) c from messages where session_id='20261124_143135_dc7ad9' order by id desc limit 3"):
    print(row['id'],row['role'],'|',(row['c'] or '').replace('\n',' ')[:180])
