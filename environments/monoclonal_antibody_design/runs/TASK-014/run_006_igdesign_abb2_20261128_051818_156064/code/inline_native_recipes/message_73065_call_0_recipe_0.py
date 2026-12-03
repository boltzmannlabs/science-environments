from sci_tools import terminal
N="/home/boltzmann10/new_agent_scienece_env/antibody_design/task_014_fxi_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z/alternatives_20261128T170632Z"
print("resources",terminal("nvidia-smi --query-gpu=memory.used,utilization.gpu --format=csv,noheader; free -g|head -2; flock -n /home/boltzmann10/MONOCLONAL_SUBAGENT/shared_ram_stage.lock echo RAM_FREE; flock -n /home/boltzmann10/MONOCLONAL_SUBAGENT/shared_gpu_stage.lock echo GPU_FREE")["output"])
cmd="cd %s && flock /home/boltzmann10/MONOCLONAL_SUBAGENT/shared_ram_stage.lock flock /home/boltzmann10/MONOCLONAL_SUBAGENT/shared_gpu_stage.lock env -u PYTHONHOME -u VIRTUAL_ENV -u PYTHONPATH python3 src/code/predict_abb2_phase.py > src/logs/abb2_launch.log 2>&1; echo RC=$?"%N
o=terminal(cmd,timeout=900)
print(o["output"][-300:])
print(terminal("tail -15 %s/src/logs/abb2_launch.log"%N)["output"][-1800:])