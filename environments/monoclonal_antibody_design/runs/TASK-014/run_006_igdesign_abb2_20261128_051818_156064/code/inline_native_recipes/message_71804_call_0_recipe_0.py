from sci_tools import terminal
R="/home/boltzmann10/new_agent_scienece_env/antibody_design/task_014_fxi_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z"
cmd="cd %s && flock /home/boltzmann10/MONOCLONAL_SUBAGENT/shared_gpu_stage.lock env -u PYTHONHOME -u VIRTUAL_ENV -u PYTHONPATH /home/boltzmann10/anaconda3/envs/igdesign/bin/python code/run_abb3_task14.py > logs/abb3_predict.log 2>&1; echo RC=$?"%R
o=terminal(cmd,timeout=900)
print(o["output"][-500:])
print(terminal("tail -20 %s/logs/abb3_predict.log"%R)["output"][-2500:])
print(terminal("find %s/raw/abb3_structures -name '*.pdb' | wc -l"%R)["output"])