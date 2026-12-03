import sqlite3

con = sqlite3.connect("file:/home/boltzmann10/.sci/state.db?mode=ro", uri=True)
def descendants(root):
    out, level = [], [root]
    while level:
        nxt = []
        for s in level:
            for (cid, src, mc) in con.execute("SELECT id, created_source, message_count FROM sessions WHERE parent_session_id=?", (s,)):
                out.append((cid, src, mc)); nxt.append(cid)
        level = nxt
    return out

tree = descendants("20261124_144106_4b9a2f")
for cid, src, mc in tree:
    print(cid, src, mc)
print()
# coordinator latest messages
rows = con.execute("""SELECT rowid, role, substr(COALESCE(content,''),1,130), tool_name FROM messages 
WHERE session_id='20261124_144438_45a10c' ORDER BY rowid DESC LIMIT 6""").fetchall()
for r in reversed(rows):
    print(r)
con.close()
