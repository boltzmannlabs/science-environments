from sci_tools import terminal
RUN="/home/boltzmann10/new_agent_scienece_env/antibody_design/task_013_c5_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z"
print(terminal(f"cat {RUN}/runs/pools/pilot_hcdr3.csv; echo '--- GPU now ---'; nvidia-smi --query-gpu=memory.used,utilization.gpu --format=csv; free -m | sed -n '2p'; fuser -v /home/boltzmann10/MONOCLONAL_SUBAGENT/shared_gpu_stage.lock /home/boltzmann10/MONOCLONAL_SUBAGENT/shared_ram_stage.lock 2>&1 | head -10")["output"])
