import sqlite3

con = sqlite3.connect("file:/home/boltzmann10/.sci/state.db?mode=ro", uri=True)
sid = "20261124_144106_4b9a2f"
rows = con.execute("""SELECT rowid, role, substr(COALESCE(content,''),1,140), tool_name FROM messages 
WHERE session_id=? ORDER BY rowid""", (sid,)).fetchall()
print(f"{len(rows)} messages")
for r in rows[-8:]:
    print(r)
con.close()
