import sqlite3, os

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
con.close()

rdir = "/home/boltzmann10/new_agent_scienece_env/antibody_design/task_007_huj3_gp120_fixed_framework_design/research"
print("\nworkers:", sorted(os.listdir(rdir + "/workers")))
print("returns exists:", os.path.isdir(rdir + "/returns"))
# workflow scientist current
rows = con.execute("""SELECT rowid, role, substr(COALESCE(content,''),1,120) FROM messages 
WHERE session_id='20261124_152501_614e9b' ORDER BY rowid DESC LIMIT 2""").fetchall()
print(rows)
