from pathlib import Path
p = Path("/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task5_subagent/code/s03_build_arms.py")
t = p.read_text()
# 1) GPU/OpenCL minimization instead of CPU, guarded by the shared exclusive lock
t = t.replace('''# platform: CPU for reproducible minimization; GPU lock not needed for this stage
platform = Platform.getPlatformByName("CPU")''',
'''# bounded heavy GPU minimization under the shared exclusive cross-task lock
import fcntl, subprocess as _sp
LOCK = "/home/boltzmann10/MONOCLONAL_SUBAGENT/shared_gpu_stage.lock"
lock_fd = open(LOCK, "a+")
try:
    fcntl.flock(lock_fd, fcntl.LOCK_EX | fcntl.LOCK_NB)
except BlockingIOError:
    print("shared GPU lock busy (sibling task); will retry-loop bounded", flush=True)
    import time as _t
    got = False
    for _ in range(120):  # bounded: ~2 h of 60-s retries, then exit nonzero for requeue
        _t.sleep(60)
        try:
            fcntl.flock(lock_fd, fcntl.LOCK_EX | fcntl.LOCK_NB); got = True; break
        except BlockingIOError:
            continue
    if not got:
        raise SystemExit(75)  # EBUSY convention: re-queueable
try:
    _sp.run(["nvidia-smi"], capture_output=True)  # presence probe only
    platform = Platform.getPlatformByName("OpenCL")
    plat_props = {"OpenCLPrecision": "single"}
except Exception:
    platform = Platform.getPlatformByName("CPU")
    plat_props = {}''')
t = t.replace('''    sim = app.Simulation(fixer.topology, system, integ, platform)''',
'''    sim = app.Simulation(fixer.topology, system, integ, platform, plat_props)''')
# 2) release lock at end
t = t.replace('''json.dump(manifest, open(os.path.join(OUT, "build_manifest.json"), "w"), indent=1)
print("build manifest written")''',
'''json.dump(manifest, open(os.path.join(OUT, "build_manifest.json"), "w"), indent=1)
print("build manifest written")
finally:
    fcntl.flock(lock_fd, fcntl.LOCK_UN); lock_fd.close()''')
p.write_text(t)
print("s03 updated for OpenCL + shared lock")
# verify structure: lock acquisition wraps the whole arm loop? ensure indentation valid
import ast
ast.parse(t); print("syntax OK")