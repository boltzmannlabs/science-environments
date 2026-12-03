import subprocess, os, glob

env_root = "/home/boltzmann10/new_agent_scienece_env/science-environments/environments/antibody_design"

# benchmark folder
print("=== benchmark dir ===")
p = os.path.join(env_root, "benchmark/monoclonal_antibody_design/task_007_huj3_gp120_fixed_framework_design")
for root, dirs, files in os.walk(p):
    dirs.sort(); files.sort()
    for f in files:
        fp = os.path.join(root, f)
        print(fp.replace(env_root+"/",""), os.path.getsize(fp))

print("\n=== src/task_007 ===")
for d in glob.glob(os.path.join(env_root, "src/task_007_huj3_gp120_fixed_framework_design/*")):
    print(d)

print("\n=== results/task_007 ===")
for d in glob.glob(os.path.join(env_root, "results/task_007_huj3_gp120_fixed_framework_design/*")):
    print(d)

print("\n=== results dir listing ===")
for d in sorted(glob.glob(os.path.join(env_root, "results/*"))):
    print(d)

print("\n=== configs/task_007 ===")
for d in glob.glob(os.path.join(env_root, "configs/task_007_huj3_gp120_fixed_framework_design/*")):
    print(d)

# prior run in antibody_design workdir
print("\n=== prior workdir runs (antibody_design) ===")
wd = "/home/boltzmann10/new_agent_scienece_env/antibody_design"
if os.path.isdir(wd):
    for d in sorted(os.listdir(wd)):
        print(d)
