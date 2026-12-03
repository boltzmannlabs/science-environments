import sqlite3, json
db=sqlite3.connect('/home/boltzmann10/.sci/state.db')
# look at get_session_model_config_value implementation target: maybe stored per-session in state_meta or separate table
tabs=[r[0] for r in db.execute("select name from sqlite_master where type='table'")]
print(tabs)
cols=[r[1] for r in db.execute("PRAGMA table_info(state_meta)").fetchall()]
print(cols)
for r in db.execute("select * from state_meta limit 5"): print(str(r)[:150])
