from sci_tools import terminal, search_files

# Survey the task output dir and the environment spec/config docs
out = terminal("find /home/boltzmann10/new_agent_scienece_env/antibody_design/task_006_vhh_ha_rsv_fixed_framework_design -maxdepth 3 -type d | sort", timeout=60)
print(out["output"][:6000])
print("---files top level---")
out2 = terminal("ls -la /home/boltzmann10/new_agent_scienece_env/antibody_design/task_006_vhh_ha_rsv_fixed_framework_design/", timeout=60)
print(out2["output"][:4000])
