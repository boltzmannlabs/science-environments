from pathlib import Path
import ast
ROOT = Path("/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task5_subagent")
p = ROOT/"code/s08_md.py"; t = p.read_text()
old = '''LOCK = "/home/boltzmann10/MONOCLONAL_SUBAGENT/shared_gpu_stage.lock"
lock_fd = open(LOCK, "a+")
got = False
for attempt in range(30):
    try:
        fcntl.flock(lock_fd, fcntl.LOCK_EX | fcntl.LOCK_NB); got = True; break
    except BlockingIOError:
        print(f"shared GPU lock busy (sibling task); retry {attempt+1}/30 in 120s", flush=True)
        time.sleep(120)
if not got:
    raise SystemExit(75)'''
new = '''# The scheduler's runner already holds the SHARED exclusive GPU lock for this stage
# (inherited file descriptor; --gpu-fd). We must NOT flock the same file here - doing so
# deadlocks against our own holder. The runner releases the lock when this stage exits.
print("GPU lock: held by the scheduler runner for this bounded stage (inherited fd); no self-flock", flush=True)'''
assert old in t
t = t.replace(old, new)
old2 = '''    json.dump(inv, open(os.path.join(MD, "md_inventory.json"), "w"), indent=1)
    print("wrote md_run_log.json")
finally:
    fcntl.flock(lock_fd, fcntl.LOCK_UN); lock_fd.close()'''
new2 = '''    json.dump(inv, open(os.path.join(MD, "md_inventory.json"), "w"), indent=1)
    print("wrote md_run_log.json")'''
assert old2 in t
t = t.replace(old2, new2)
t = t.replace("import json, os, time, collections, fcntl\n", "import json, os, time, collections\n")
p.write_text(t); ast.parse(t); print("s08 self-deadlock fixed")