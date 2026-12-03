import sqlite3

con = sqlite3.connect("file:/home/boltzmann10/.sci/state.db?mode=ro", uri=True)
# what are the three leaves doing right now
for leaf in ["20261124_145435_398f56", "20261124_145434_c33eba", "20261124_145434_241212"]:
    rows = con.execute("""SELECT rowid, role, substr(COALESCE(content,''),1,140), tool_name FROM messages 
    WHERE session_id=? ORDER BY rowid DESC LIMIT 2""", (leaf,)).fetchall()
    print("=", leaf)
    for r in reversed(rows):
        print("  ", r)
con.close()
