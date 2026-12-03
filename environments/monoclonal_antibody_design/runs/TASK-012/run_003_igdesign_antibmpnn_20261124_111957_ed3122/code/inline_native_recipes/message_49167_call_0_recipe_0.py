import sqlite3
db=sqlite3.connect('file:/home/boltzmann10/.sci/state.db?mode=ro',uri=True); db.row_factory=sqlite3.Row
r=db.execute("select message_count,end_reason from sessions where id='20261124_143135_dc7ad9'").fetchone()
print('vehicle msgs:',r['message_count'],'end:',r['end_reason'])
