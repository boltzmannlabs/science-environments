from sci_tools import terminal
# Check raw outputs, report_v2 state, v3 artifacts, and the execution plan/manifest
r = terminal("find /home/boltzmann10/new_agent_scienece_env/antibody_design/task_012_acvr2b_igdesign_cdr_redesign/acvr2b_results/raw -maxdepth 2 | sort | head -80; echo ===; ls -la /home/boltzmann10/new_agent_scienece_env/antibody_design/task_012_acvr2b_igdesign_cdr_redesign/.execution/attempts 2>/dev/null | head -40")
print(r["output"][:8000])
