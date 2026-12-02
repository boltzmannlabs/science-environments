import os
t12 = "/home/boltzmann10/new_agent_scienece_env/antibody_design/task_012_acvr2b_igdesign_cdr_redesign/research"
print(sorted(os.listdir(t12)))
print()
print(sorted(os.listdir(t12 + "/returns")) if os.path.isdir(t12 + "/returns") else "no returns dir")
