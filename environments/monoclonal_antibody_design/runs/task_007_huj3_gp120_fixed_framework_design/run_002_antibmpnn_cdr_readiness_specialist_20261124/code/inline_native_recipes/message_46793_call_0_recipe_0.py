import sqlite3, json

con = sqlite3.connect("/home/boltzmann10/.sci/state.db")
row = con.execute("SELECT id, model_config FROM sessions WHERE id LIKE '20261124_111714%'").fetchone()
print("session:", row[0] if row else None)
mc = json.loads(row[1]) if row and row[1] else {}
print("model_config keys:", list(mc.keys()))
ss = mc.get("saved_specialists")
if isinstance(ss, dict):
    print("saved_specialists names:", sorted(ss.keys()))
else:
    print("saved_specialists:", ss)
# also check sessions with this id prefix in messages? Check a working session (task 6-12 sibling from same monitor) e.g. any session with saved specialists
rows = con.execute("SELECT id, substr(model_config,1,50) FROM sessions ORDER BY started_at DESC LIMIT 15").fetchall()
for r in rows:
    print(r)
con.close()
