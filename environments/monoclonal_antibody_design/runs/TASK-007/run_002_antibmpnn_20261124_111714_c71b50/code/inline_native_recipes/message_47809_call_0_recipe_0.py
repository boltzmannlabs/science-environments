import sqlite3, time

con = sqlite3.connect("file:/home/boltzmann10/.sci/state.db?mode=ro", uri=True)
sid = "20261124_144106_4b9a2f"
# any subagent children spawned?
rows = con.execute("SELECT id, parent_session_id, created_source, message_count FROM sessions WHERE parent_session_id=?", (sid,)).fetchall()
print("children:", rows)
con.close()
