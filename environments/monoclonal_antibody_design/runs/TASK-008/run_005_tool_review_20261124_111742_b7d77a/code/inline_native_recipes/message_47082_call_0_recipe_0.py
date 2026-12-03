import sqlite3, json
db = sqlite3.connect('file:/home/boltzmann10/.sci/state.db?mode=ro', uri=True)
cur = db.cursor()
cur.execute("PRAGMA table_info(sessions)")
cols = [r[1] for r in cur.fetchall()]
print(cols)
cur.execute("SELECT session_id FROM sessions WHERE session_id LIKE '%b7d77a%'")
print(cur.fetchall())
