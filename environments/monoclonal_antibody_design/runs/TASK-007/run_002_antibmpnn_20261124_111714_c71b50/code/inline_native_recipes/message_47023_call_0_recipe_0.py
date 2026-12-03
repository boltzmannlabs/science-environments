import subprocess, glob

r = subprocess.run("which sci; ls -la /home/boltzmann10/.local/bin/ 2>/dev/null | head; ls /home/boltzmann10/.sci/bin 2>/dev/null", shell=True, capture_output=True, text=True)
print(r.stdout, r.stderr)

# how does the continuation harness launch chats? check the task7 dir for launcher scripts
import os
base = "/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_6_12_20261124T111609Z"
for root, dirs, files in os.walk(base):
    dirs.sort()
    depth = root.replace(base, "").count(os.sep)
    if depth > 2: continue
    print(root.replace(base,".") + "/", " | ".join(sorted(files)[:10]))
