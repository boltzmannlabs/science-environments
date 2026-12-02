import os

env_root = "/home/boltzmann10/new_agent_science_env/science-environments/environments/antibody_design"
p5 = os.path.join(env_root, "src/task_005_gal3bp_glycan_aware_interface_refinement")
for run in sorted(os.listdir(p5)):
    print("src/task_005/" + run)
    p = os.path.join(p5, run)
    for root, dirs, files in os.walk(p):
        dirs.sort(); files.sort()
        print("  " + root.replace(p, ".") + "/" + " | ".join(files[:12]) + (" ..." if len(files) > 12 else ""))

c5 = os.path.join(env_root, "configs/task_005_gal3bp_glycan_aware_interface_refinement")
print()
for f in sorted(os.listdir(c5)):
    print("configs/task_005/" + f)
    print(open(os.path.join(c5, f)).read())
