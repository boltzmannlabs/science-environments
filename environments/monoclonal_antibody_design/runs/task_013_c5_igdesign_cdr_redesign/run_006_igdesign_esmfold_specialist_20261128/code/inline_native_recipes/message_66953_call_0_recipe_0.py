from sci_tools import terminal
RUN="/home/boltzmann10/new_agent_scienece_env/antibody_design/task_013_c5_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z"
# check live resources before launch
print(terminal("nvidia-smi --query-gpu=memory.used,utilization.gpu --format=csv; free -m | sed -n '2p'; fuser -v /home/boltzmann10/MONOCLONAL_SUBAGENT/shared_gpu_stage.lock 2>&1 | head -5")["output"])
# launch pilot with lock via flock, clean env, capture log; foreground with generous timeout
cmd=f"""env -u PYTHONPATH -u PYTHONHOME PYTHONPATH=/home/boltzmann10/agent_sci_boltpro_errors_tools/igdesign/src:/home/boltzmann10/agent_sci_boltpro_errors_tools/igdesign \
flock -x /home/boltzmann10/MONOCLONAL_SUBAGENT/shared_gpu_stage.lock \
/home/boltzmann10/anaconda3/envs/igdesign/bin/python {RUN}/code/run_igdesign_task13.py --config {RUN}/configs/sampling_configs/pilot_hcdr3.yaml > {RUN}/logs/pilot_hcdr3.log 2>&1; echo EXIT=$?; tail -25 {RUN}/logs/pilot_hcdr3.log"""
r=terminal(cmd, timeout=600)
print(r["output"][-4000:])
