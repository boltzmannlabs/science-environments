import sqlite3, os, json, time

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

print("tree:")
for cid, src, mc in descendants("20261124_144106_4b9a2f"):
    row = con.execute("SELECT ended_at, end_reason FROM sessions WHERE id=?", (cid,)).fetchone()
    print(" ", cid, src, "msgs:", mc, "end:", row[1])
con.close()

rdir = "/home/boltzmann10/new_agent_scienece_env/antibody_design/task_007_huj3_gp120_fixed_framework_design/research"
print("\nreturns:", os.path.isdir(rdir + "/returns") and sorted(os.listdir(rdir + "/returns")))
print("workers:", sorted(os.listdir(rdir + "/workers")))
