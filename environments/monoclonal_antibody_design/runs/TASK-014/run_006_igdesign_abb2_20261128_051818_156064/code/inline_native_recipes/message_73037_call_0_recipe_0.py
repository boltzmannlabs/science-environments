from sci_tools import terminal
import hashlib,os
N="/home/boltzmann10/new_agent_scienece_env/antibody_design/task_014_fxi_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z/alternatives_20261128T170632Z"
W="/home/boltzmann10/new_agent_scienece_env/antibody_design/task_015_il36r_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z/src/code/run_abb2_lib.py"
print("wrapper sha",hashlib.sha256(open(W,'rb').read()).hexdigest())
probe="import sys, json, torch; from ImmuneBuilder import ABodyBuilder2; m=ABodyBuilder2(); print('ABB2_OK', torch.__version__, torch.cuda.is_available()); print('weights', getattr(m,'path',None))"
p="/tmp/abb2_qualify.py";open(p,"w").write(probe)
o=terminal("env -u PYTHONPATH -u PYTHONHOME -u VIRTUAL_ENV /home/boltzmann10/anaconda3/envs/rl_structure/bin/python %s 2>&1 | tail -25"%p,timeout=300)
print(o["output"][-3000:])