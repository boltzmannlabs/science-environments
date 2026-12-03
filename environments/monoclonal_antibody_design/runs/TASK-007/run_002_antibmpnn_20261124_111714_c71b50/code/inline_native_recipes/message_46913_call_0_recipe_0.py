import sqlite3, json

con = sqlite3.connect("/home/boltzmann10/.sci/state.db")
cur_sid = "20261124_111714_c71b50"

# check what sessions exist for the current chat and their parent/child relationship
rows = con.execute("""SELECT id, parent_session_id, started_at, ended_at, end_reason, message_count, cwd
FROM sessions WHERE cwd LIKE '%task_007%' OR id=? ORDER BY started_at""", (cur_sid,)).fetchall()
for r in rows:
    print(r)
con.close()
