import sqlite3

con = sqlite3.connect("file:/home/boltzmann10/.sci/state.db?mode=ro", uri=True)
# All sessions in the tree ended with agent_close but research/returns/research_return.json was never written.
# Check the specialist's and vehicle's final messages for the returned summary
for sid, name in [("20261124_144149_98e912","specialist"), ("20261124_144438_45a10c","coordinator")]:
    rows = con.execute("""SELECT rowid, role, substr(COALESCE(content,''),1,600) FROM messages 
    WHERE session_id=? AND role='assistant' ORDER BY rowid DESC LIMIT 1""", (sid,)).fetchall()
    print(f"===== {name} final assistant:")
    for r in rows:
        print(r[2][:600])
    print()
con.close()
