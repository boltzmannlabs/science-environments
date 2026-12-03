from sci_tools import terminal
R="/home/boltzmann10/new_agent_scienece_env/antibody_design/task_014_fxi_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z"
for tag in ["hcdr123_1shot","hcdr3_best100","hcdr123_best100"]:
    cmd="cd %s && flock /home/boltzmann10/MONOCLONAL_SUBAGENT/shared_gpu_stage.lock env -u PYTHONHOME -u VIRTUAL_ENV PYTHONPATH=/home/boltzmann10/agent_sci_boltpro_errors_tools/igdesign:/home/boltzmann10/agent_sci_boltpro_errors_tools/igdesign/src /home/boltzmann10/anaconda3/envs/igdesign/bin/python code/run_igdesign_mmap.py inputs/%s.yaml > logs/%s.log 2>&1; echo %s_RC=$?"%(R,tag,tag,tag)
    o=terminal(cmd,timeout=900)
    print(o["output"][-200:])
    print(terminal("tail -3 %s/logs/%s.log"%(R,tag))["output"][-500:])
print("=== outputs ===")
print(terminal("for f in %s/results/raw/*samples.csv; do echo -n \"$f \"; wc -l < $f; done"%R)["output"])