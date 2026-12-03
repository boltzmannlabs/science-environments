import os

env_root = "/home/boltzmann10/new_agent_scienece_env/science-environments/environments/antibody_design"
print(os.listdir(os.path.join(env_root, "src")))
p5 = os.path.join(env_root, "src", "task_005_gal3bp_glycan_aware_interface_refinement")
if not os.path.isdir(p5):
    # maybe different name
    import glob
    print([x for x in os.listdir(os.path.join(env_root, "src")) if "005" in x])
else:
    for run in sorted(os.listdir(p5)):
        print("src/task_005/" + run)
        p = os.path.join(p5, run)
        for root, dirs, files in os.walk(p):
            dirs.sort(); files.sort()
            print("  " + root.replace(p, ".") + "/ " + " | ".join(files[:14]) + (" ..." if len(files) > 14 else ""))

c5 = os.path.join(env_root, "configs")
print()
print(sorted(os.listdir(c5)))
