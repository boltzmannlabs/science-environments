from sci_tools import terminal
print(terminal("""
echo '=== prior task013 results tree ==='
find /home/boltzmann10/new_agent_scienece_env/antibody_design/results/task_013_c5_igdesign_cdr_redesign -maxdepth 3 -type f 2>/dev/null | sort | sed -n '1,160p'
echo '=== prior task013 src tree ==='
find /home/boltzmann10/new_agent_scienece_env/antibody_design/src/task_013_c5_igdesign_cdr_redesign -maxdepth 3 -type f 2>/dev/null | sort | sed -n '1,160p'
echo '=== prior task013 configs ==='
find /home/boltzmann10/new_agent_scienece_env/antibody_design/configs/task_013_c5_igdesign_cdr_redesign -maxdepth 2 -type f 2>/dev/null | sort
echo '=== lock holders (fuser) ==='
fuser -v /home/boltzmann10/MONOCLONAL_SUBAGENT/shared_gpu_stage.lock /home/boltzmann10/MONOCLONAL_SUBAGENT/shared_ram_stage.lock 2>&1 | sed -n '1,20p'
""")["output"])
