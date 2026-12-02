import sqlite3, json, time

con = sqlite3.connect("file:/home/boltzmann10/.sci/state.db?mode=ro", uri=True)
sid = "20261124_144106_4b9a2f"
for attempt in range(3):
    rows = con.execute("""SELECT rowid, role, substr(COALESCE(content,''),1,180), tool_name FROM messages 
    WHERE session_id=? ORDER BY rowid""", (sid,)).fetchall()
    print(f"--- attempt {attempt}: {len(rows)} messages")
    for r in rows:
        print(r)
    if rows:
        break
    time.sleep(20)
con.close()
