from sci_tools import terminal
import hashlib,os
D="/home/boltzmann10/anaconda3/envs/rl_structure/lib/python3.10/site-packages/ImmuneBuilder/trained_model"
W="/home/boltzmann10/new_agent_scienece_env/antibody_design/task_015_il36r_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z/src/code/run_abb2_lib.py"
print("wrapper",hashlib.sha256(open(W,'rb').read()).hexdigest())
for i in range(1,5):
    p=f"{D}/antibody_model_{i}"
    print(f"antibody_model_{i}",os.path.getsize(p),hashlib.sha256(open(p,'rb').read()).hexdigest())
print("ABodyBuilder2.py",hashlib.sha256(open("/home/boltzmann10/anaconda3/envs/rl_structure/lib/python3.10/site-packages/ImmuneBuilder/ABodyBuilder2.py",'rb').read()).hexdigest())