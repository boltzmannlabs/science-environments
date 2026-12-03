import sqlite3, json
db = sqlite3.connect('file:/home/boltzmann10/.sci/state.db?mode=ro', uri=True)
cur = db.cursor()
# find recent sessions from today with saved_specialists
cur.execute("SELECT id, model_config, message_count FROM sessions WHERE id LIKE '20261124%' ORDER BY id DESC LIMIT 20")
for r in cur.fetchall():
    mc = json.loads(r[1]) if r[1] else {}
    ss = mc.get('saved_specialists')
    print(r[0], r[2], list(ss.keys()) if isinstance(ss, dict) else ss)
