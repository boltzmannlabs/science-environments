from sci_tools import terminal
R="/home/boltzmann10/new_agent_scienece_env/antibody_design/task_014_fxi_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z"
cmd="cd %s && flock /home/boltzmann10/MONOCLONAL_SUBAGENT/shared_gpu_stage.lock env -u PYTHONHOME -u VIRTUAL_ENV PYTHONPATH=/home/boltzmann10/agent_sci_boltpro_errors_tools/igdesign:/home/boltzmann10/agent_sci_boltpro_errors_tools/igdesign/src /home/boltzmann10/anaconda3/envs/igdesign/bin/python code/run_igdesign_mmap.py inputs/hcdr3_1shot.yaml > logs/hcdr3_1shot.log 2>&1; echo RC=$?"%R
o=terminal(cmd,timeout=420)
print(o["output"][-2500:])
print("=== tail log ===")
print(terminal("tail -30 %s/logs/hcdr3_1shot.log"%R)["output"][-3000:])
print("=== outputs ===")
print(terminal("find %s/results/raw -type f -printf '%%p %%s\\n' | head -20"%R)["output"])