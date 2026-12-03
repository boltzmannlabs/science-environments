import sqlite3, json
db=sqlite3.connect('/home/boltzmann10/.sci/state.db')
mc=db.execute("select model_config from sessions where id='20261124_111938_b27932'").fetchone()[0]
d=json.loads(mc)
print("has saved_specialists:", 'saved_specialists' in d)
if 'saved_specialists' in d: print(list(d['saved_specialists'].keys())[:5])
