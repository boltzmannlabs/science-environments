import os
R='/home/boltzmann10/new_agent_scienece_env/antibody_design/task_011_il17a_igdesign_cdr_redesign/results'
raw=os.path.join(R,'raw'); st=os.path.join(R,'structures')
print("== results/"); [print(f, os.path.getsize(os.path.join(R,f))) for f in sorted(os.listdir(R))]
print("== raw/"); [print(f, os.path.getsize(os.path.join(raw,f))) for f in sorted(os.listdir(raw))]
print("== structures/ count:", len(os.listdir(st)))
for f in sorted(os.listdir(st)): print(" ", f, os.path.getsize(os.path.join(st,f)))
