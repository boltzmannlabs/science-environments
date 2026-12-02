import os

env_root = "/home/boltzmann10/new_agent_scienece_env/science-environments/environments/antibody_design"

# Inspect one completed exemplar: task_005 (results + src + configs)
for section in ["results", "src", "configs"]:
    base = os.path.join(env_root, section)
    print(f"=== {section}/ ===")
    for d in sorted(os.listdir(base)):
        if "task_005" in d or "task_004" in d:
            print(d)
print()

r5 = os.path.join(env_root, "results/task_005_gal3bp_glycan_aware_interface_refinement")
for run in sorted(os.listdir(r5)):
    print("results/task_005/" + run)
    p = os.path.join(r5, run)
    for f in sorted(os.listdir(p)):
        fp = os.path.join(p, f)
        kind = "dir" if os.path.isdir(fp) else str(os.path.getsize(fp))
        print("   ", f, kind)
