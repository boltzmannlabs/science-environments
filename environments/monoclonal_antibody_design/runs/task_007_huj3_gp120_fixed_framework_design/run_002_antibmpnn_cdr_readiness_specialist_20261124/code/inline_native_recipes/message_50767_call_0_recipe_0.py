import sqlite3, os, json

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
# specialist + vehicle states
for sid in ["20261124_144149_98e912", "20261124_144106_4b9a2f"]:
    rows = con.execute("""SELECT rowid, role, substr(COALESCE(content,''),1,250) FROM messages 
    WHERE session_id=? ORDER BY rowid DESC LIMIT 2""", (sid,)).fetchall()
    print(f"\n{sid}:")
    for r in reversed(rows):
        print("  ", r)
con.close()

rdir = "/home/boltzmann10/new_agent_scienece_env/antibody_design/task_007_huj3_gp120_fixed_framework_design/research"
print("\nreturns:", os.path.isdir(rdir + "/returns") and sorted(os.listdir(rdir + "/returns")))
