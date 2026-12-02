from sci_tools import terminal
run = "/home/boltzmann10/new_agent_scienece_env/antibody_design/task_006_vhh_ha_rsv_fixed_framework_design/run_001_ppiflow_antibmpnn_boltz2"
lock="/home/boltzmann10/MONOCLONAL_SUBAGENT/shared_ram_stage.lock"
out = terminal(f"flock -n {lock} -c '/home/boltzmann10/anaconda3/bin/python /home/boltzmann10/.sci/cache/scratch/reagg_t6.py > {run}/logs/aggregation_fix.log 2>&1'", timeout=600)
print("exit",out.get("exit_code"))
tl=terminal(f"tail -25 {run}/logs/aggregation_fix.log",timeout=30)
print(tl["output"][:2000])
