import sqlite3, json, glob

con = sqlite3.connect("/home/boltzmann10/.sci/state.db")
# find sessions that DO have saved_specialists
rows = con.execute("SELECT id, model_config FROM sessions WHERE model_config LIKE '%saved_specialists%' ORDER BY started_at DESC LIMIT 6").fetchall()
for sid, mc in rows:
    d = json.loads(mc)
    names = sorted(d.get("saved_specialists", {}).keys())
    print(sid, "->", names[:8], "..." if len(names) > 8 else "")
con.close()
