import sqlite3, time

con = sqlite3.connect("file:/home/boltzmann10/.sci/state.db?mode=ro", uri=True)
# wait and track tree growth under vehicle
def descendants(root):
    out, level = [], [root]
    while level:
        nxt = []
        for s in level:
            for (cid, src, mc) in con.execute("SELECT id, created_source, message_count FROM sessions WHERE parent_session_id=?", (s,)):
                out.append((cid, src, mc))
                nxt.append(cid)
        level = nxt
    return out

for i in range(2):
    print(descendants("20261124_144106_4b9a2f"))
    time.sleep(30)
con.close()
