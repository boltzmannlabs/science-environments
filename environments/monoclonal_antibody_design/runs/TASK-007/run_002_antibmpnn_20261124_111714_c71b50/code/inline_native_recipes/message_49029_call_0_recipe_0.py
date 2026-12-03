import sqlite3, os, glob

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
print("\nresearch dir:", sorted(os.listdir(rdir)))
if os.path.isdir(rdir + "/returns"):
    print("returns:", sorted(os.listdir(rdir + "/returns")))
# any worker artifacts
for p in glob.glob(rdir + "/**/*", recursive=True):
    if os.path.isfile(p):
        print(p.replace(rdir, "."), os.path.getsize(p))
