import sqlite3, time

con = sqlite3.connect("file:/home/boltzmann10/.sci/state.db?mode=ro", uri=True)
# track the dispatch tree under the vehicle
def kids(sid):
    return con.execute("SELECT id, created_source, message_count FROM sessions WHERE parent_session_id=?", (sid,)).fetchall()

tree = ["20261124_144106_4b9a2f"]
level = tree[:]
while level:
    nxt = []
    for s in level:
        for k in kids(s):
            print(k)
            nxt.append(k[0])
    level = nxt
con.close()
