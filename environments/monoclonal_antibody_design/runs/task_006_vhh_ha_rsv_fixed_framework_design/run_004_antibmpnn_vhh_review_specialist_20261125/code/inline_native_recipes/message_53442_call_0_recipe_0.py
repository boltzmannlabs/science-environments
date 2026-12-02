from sci_tools import terminal
root = "/home/boltzmann10/new_agent_scienece_env/antibody_design/task_006_vhh_ha_rsv_fixed_framework_design"
out = terminal(f"find {root}/run_001_ppiflow_antibmpnn_boltz2 -maxdepth 4 -type f | sort | head -200", timeout=60)
print(out["output"][:12000])
