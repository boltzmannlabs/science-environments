import sqlite3

con = sqlite3.connect("file:/home/boltzmann10/.sci/state.db?mode=ro", uri=True)
# 5th leaf = evidence reviewer (20261124_154945_0211aa)
rows = con.execute("""SELECT rowid, role, substr(COALESCE(content,''),1,160), tool_name FROM messages 
WHERE session_id='20261124_154945_0211aa' ORDER BY rowid""").fetchall()
print("first:")
for r in rows[:2]:
    print("  ", r)
print("last:")
for r in rows[-3:]:
    print("  ", r)
con.close()
