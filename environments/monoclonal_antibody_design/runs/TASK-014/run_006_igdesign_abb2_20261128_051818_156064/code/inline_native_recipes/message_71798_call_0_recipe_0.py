from sci_tools import terminal
import os,hashlib
R="/home/boltzmann10/new_agent_scienece_env/antibody_design/task_014_fxi_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z"
print("alias",os.path.islink(R+"/fxi_results"),"->",os.readlink(R+"/fxi_results") if os.path.islink(R+"/fxi_results") else "n/a")
print("gpu",terminal("nvidia-smi --query-gpu=memory.used,utilization.gpu --format=csv,noheader")["output"].strip())
print("lock",terminal("flock -n /home/boltzmann10/MONOCLONAL_SUBAGENT/shared_gpu_stage.lock echo FREE")["output"].strip())
# compile drivers
print("compile",terminal("python3 -m py_compile %s/code/run_abb3_task14.py %s/code/compute_scrmsd_task14.py && echo OK"%(R,R))["output"].strip())