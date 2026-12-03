import os, json

env_root = "/home/boltzmann10/new_agent_scienece_env/science-environments/environments/antibody_design"
d = os.path.join(env_root, "configs/task_005_gal3bp_glycan_aware_interface_refinement")
print(sorted(os.listdir(d)))
for f in sorted(os.listdir(d)):
    fp = os.path.join(d, f)
    if f.endswith(".json"):
        print("---", f)
        print(open(fp).read()[:700])

r = os.path.join(env_root, "results/task_005_gal3bp_glycan_aware_interface_refinement/run_001_antibmpnn_interface_refinement/run.json")
j = json.load(open(r))
print("\n=== run.json keys ===", list(j.keys()))
