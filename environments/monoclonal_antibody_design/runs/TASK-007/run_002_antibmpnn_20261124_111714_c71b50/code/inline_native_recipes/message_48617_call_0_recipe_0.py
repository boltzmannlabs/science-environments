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

for cid, src, mc in descendants("20261124_144106_4b9a2f"):
    print(cid, src, mc)
print()
# leaf workers progress
for leaf in ["20261124_145435_398f56", "20261124_145434_c33eba", "20261124_145434_241212"]:
    rows = con.execute("""SELECT rowid, role, substr(COALESCE(content,''),1,110), tool_name FROM messages 
    WHERE session_id=? ORDER BY rowid LIMIT 1""", (leaf,)).fetchall()
    print(leaf, "->", rows[0][2][:100] if rows else None)
con.close()
