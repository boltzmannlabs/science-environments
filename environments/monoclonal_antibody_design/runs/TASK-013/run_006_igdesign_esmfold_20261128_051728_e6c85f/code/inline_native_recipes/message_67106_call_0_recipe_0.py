from sci_tools import terminal
import time, os, hashlib, json
RUN="/home/boltzmann10/new_agent_scienece_env/antibody_design/task_013_c5_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z"
def admit():
    r=terminal("nvidia-smi --query-gpu=memory.used,utilization.gpu --format=csv,noheader,nounits; free -m | sed -n '2p'")["output"].strip().split("\n")
    used=[int(x.strip()) for x in r[0].split(",")]; avail=int(r[1].split()[6])
    return used[0],used[1],avail
for attempt in range(30):
    mu,util,ram=admit()
    if util<90 and 24576-mu>=19524 and ram>=2048:
        print(f"clear at attempt {attempt}: gpu={mu}MiB util={util}% ram={ram}MiB"); break
    print(f"wait {attempt}: util={util}% gpu={mu}MiB"); time.sleep(20)
else:
    print("GPU still busy after 10min")
