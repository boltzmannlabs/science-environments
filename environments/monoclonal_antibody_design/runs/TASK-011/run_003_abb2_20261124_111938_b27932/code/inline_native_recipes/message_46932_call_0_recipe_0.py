import sqlite3, json
db=sqlite3.connect('/home/boltzmann10/.sci/state.db')
mc=db.execute("select model_config from sessions where id='20261124_111938_b27932'").fetchone()[0]
d=json.loads(mc)
print("keys:", list(d.keys()))
ss=d.get('saved_specialists')
if ss: print("saved_specialists:", list(ss.keys()))
else: print("NO saved_specialists key")
