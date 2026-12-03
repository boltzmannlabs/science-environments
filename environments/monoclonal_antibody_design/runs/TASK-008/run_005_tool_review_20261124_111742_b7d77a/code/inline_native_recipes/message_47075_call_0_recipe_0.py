import sqlite3, json
db = sqlite3.connect('file:/home/boltzmann10/.sci/state.db?mode=ro', uri=True)
cur = db.cursor()
cur.execute("SELECT name FROM sqlite_master WHERE type='table'")
print([r[0] for r in cur.fetchall()])
