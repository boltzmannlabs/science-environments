from sci_tools import terminal
R="/home/boltzmann10/new_agent_scienece_env/antibody_design/task_014_fxi_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z"
print(terminal("cd %s && python3 code/make_configs.py && ls -l inputs/*.yaml"%R)["output"])
print(terminal("nvidia-smi --query-gpu=memory.used,utilization.gpu --format=csv; free -g | head -2")["output"])
# acquire GPU lock and run 1-shot smoke (bounded)
print(terminal("flock -n /home/boltzmann10/MONOCLONAL_SUBAGENT/shared_gpu_stage.lock echo LOCK_OK")["output"])