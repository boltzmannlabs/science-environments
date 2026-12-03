import sqlite3, json

con = sqlite3.connect("/home/boltzmann10/.sci/state.db")
rows = con.execute("SELECT delegation_id, origin_session_id, state, delivery_state FROM async_delegations WHERE origin_session_id='20261124_111714_c71b50' OR delegation_id LIKE '%dd21c549%'").fetchall()
for r in rows:
    print(r)
con.close()
