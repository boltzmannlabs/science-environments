import os, glob

wd = "/home/boltzmann10/new_agent_scienece_env/antibody_design"
t7 = os.path.join(wd, "task_007_huj3_gp120_fixed_framework_design")

print("=== task_007 workdir tree ===")
for root, dirs, files in os.walk(t7):
    dirs.sort(); files.sort()
    rel = root.replace(t7, ".")
    if any(x in root for x in [".execution", "__pycache__"]):
        print(rel, "  <skipped internals, exists>" if ".execution" in root else "")
        dirs[:] = [d for d in dirs if d not in (".execution","__pycache__")]
        continue
    print(rel + "/")
    for f in files[:40]:
        print("   ", f, os.path.getsize(os.path.join(root,f)))
