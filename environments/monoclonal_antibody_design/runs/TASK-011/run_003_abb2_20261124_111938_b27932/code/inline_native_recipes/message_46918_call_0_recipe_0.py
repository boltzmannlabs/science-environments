import sqlite3
db=sqlite3.connect('/home/boltzmann10/.sci/state.db')
cols=[r[1] for r in db.execute("PRAGMA table_info(sessions)").fetchall()]
print("sessions cols:",cols)
row=db.execute("select * from sessions where id='20261124_111938_b27932'").fetchone()
if row:
    d=dict(zip(cols,row))
    for k in ('id','model_config','saved_specialists'):
        if k in d: print(k,'=',str(d[k])[:200])
# check messages count
print("msgs:", db.execute("select count(*) from messages where session_id='20261124_111938_b27932'").fetchone())
