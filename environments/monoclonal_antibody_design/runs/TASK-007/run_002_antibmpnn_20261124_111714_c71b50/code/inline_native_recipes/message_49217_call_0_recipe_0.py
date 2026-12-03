import sqlite3

con = sqlite3.connect("file:/home/boltzmann10/.sci/state.db?mode=ro", uri=True)
# 4th leaf (20261124_152501_614e9b) = workflow scientist? check its first user message + current state
rows = con.execute("""SELECT rowid, role, substr(COALESCE(content,''),1,150), tool_name FROM messages 
WHERE session_id='20261124_152501_614e9b' ORDER BY rowid""", ).fetchall()
for r in rows[:2]:
    print(r)
print("...")
for r in rows[-2:]:
    print(r)
con.close()
