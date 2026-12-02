import os, json

env_root = "/home/boltzmann10/new_agent_science_env/science-environments/environments/antibody_design"

# config record example
c = os.path.join(env_root, "configs/task_005_gal3bp_glycan_aware_interface_refinement/run_001_antibmpnn_interface_refinement.json")
print("=== configs run_001 ===")
print(open(c).read()[:800])
print()

# run.json example (compact)
r = os.path.join(env_root, "results/task_005_gal3bp_glycan_aware_interface_refinement/run_001_antibmpnn_interface_refinement/run.json")
j = json.load(open(r))
print("=== run.json keys ===", list(j.keys()))
print(json.dumps(j, indent=1)[:2500])
