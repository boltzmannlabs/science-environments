import sqlite3, json

con = sqlite3.connect("/home/boltzmann10/.sci/state.db")
# task12's MAIN (20261124_111957_ed3122) created a vehicle session 20261124_143135_dc7ad9 / 20261124_143221_61a501 
# Look at how the vehicle was launched — find messages in MAIN describing launch, and the vehicle's first user message + delegation
for sid in ["20261124_143135_dc7ad9", "20261124_143221_61a501"]:
    row = con.execute("SELECT id, parent_session_id, created_source, message_count FROM sessions WHERE id=?", (sid,)).fetchone()
    print(row)
    rows = con.execute("""SELECT rowid, role, substr(COALESCE(content,''),1,180), tool_name FROM messages 
    WHERE session_id=? ORDER BY rowid LIMIT 12""", (sid,)).fetchall()
    for r in rows:
        print("  ", r)
    print()
con.close()
