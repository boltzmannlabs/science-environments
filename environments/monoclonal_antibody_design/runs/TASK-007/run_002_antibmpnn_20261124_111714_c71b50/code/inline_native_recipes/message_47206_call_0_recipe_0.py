import sqlite3, json

con = sqlite3.connect("/home/boltzmann10/.sci/state.db")
# check delivery_obligations and async_delegations for this session — is the failed delegation tracked?
rows = con.execute("SELECT * FROM async_delegations LIMIT 1").fetchall()
cols = [c[1] for c in con.execute("PRAGMA table_info(async_delegations)")]
print("async_delegations cols:", cols)
rows = con.execute("SELECT assignment_id, status, session_id FROM async_delegations WHERE session_id='20261124_111714_c71b50' OR assignment_id LIKE 'dd21c549%'").fetchall()
print(rows)
rows2 = con.execute("SELECT * FROM delivery_obligations WHERE session_id='20261124_111714_c71b50'").fetchall()
cols2 = [c[1] for c in con.execute("PRAGMA table_info(delivery_obligations)")]
print("delivery cols:", cols2, "rows:", rows2[:3])
con.close()
