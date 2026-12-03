import sqlite3, json
db = sqlite3.connect('file:/home/boltzmann10/.sci/state.db?mode=ro', uri=True)
cur = db.cursor()
cur.execute("SELECT id, model_config FROM sessions WHERE id LIKE '%b7d77a%'")
for r in cur.fetchall():
    print(r[0])
    mc = json.loads(r[1]) if r[1] else {}
    print('saved_specialists present:', 'saved_specialists' in mc)
    if 'saved_specialists' in mc:
        print(list(mc['saved_specialists'].keys()))
