from sci_tools import terminal
N="/home/boltzmann10/new_agent_scienece_env/antibody_design/task_014_fxi_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z/alternatives_20261128T170632Z"
# nested flock: GPU then RAM, both shared locks, no re-lock of inherited fd
cmd="cd %s && flock /home/boltzmann10/MONOCLONAL_SUBAGENT/shared_gpu_stage.lock flock /home/boltzmann10/MONOCLONAL_SUBAGENT/shared_ram_stage.lock env -u PYTHONHOME -u VIRTUAL_ENV -u PYTHONPATH /home/boltzmann10/anaconda3/envs/igdesign/bin/python src/code/predict_abb3_phase.py > src/logs/abb3_predict.log 2>&1; echo RC=$?"%N
o=terminal(cmd,timeout=900)
print(o["output"][-300:])
print(terminal("tail -6 %s/src/logs/abb3_predict.log"%N)["output"][-1200:])
print(terminal("find %s/results/raw/abb3_structures -name '*.pdb' | wc -l"%N)["output"])