from sci_tools import terminal
run = "/home/boltzmann10/new_agent_scienece_env/antibody_design/task_006_vhh_ha_rsv_fixed_framework_design/run_001_ppiflow_antibmpnn_boltz2"
# Check RAM lock protocol and acquire for CPU stage
import os, time
lock="/home/boltzmann10/MONOCLONAL_SUBAGENT/shared_ram_stage.lock"
print("RAM before:", terminal("free -g | head -2",timeout=30)["output"])
out = terminal(f"""flock -n {lock} -c 'echo LOCK_OK; /home/boltzmann10/anaconda3/bin/python {run}/evaluation/run_prodigy.py > {run}/logs/prodigy_all.log 2>&1; echo DONE_RC=$?' """, timeout=600)
print(out["output"][:3000])
# tail log
tl = terminal(f"tail -25 {run}/logs/prodigy_all.log", timeout=30)
print("=== LOG TAIL ===")
print(tl["output"][:2500])
