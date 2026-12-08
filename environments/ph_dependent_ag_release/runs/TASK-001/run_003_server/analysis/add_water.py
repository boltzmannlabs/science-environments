
import os

RUN_DIR = "/home/<original-execution-host>/srivani/Agent_Sci_Ab/08_results/pH_dependent_Antigen_release/task_001_antibody_ph_dependent_conformational_landscape/runs/run_20261123T2112Z"
SIMS = ["parent_ph6", "parent_ph8", "fixed_ph6", "fixed_ph8"]

for name in SIMS:
    sim_dir = os.path.join(RUN_DIR, "sim", name)
    top_path = os.path.join(sim_dir, "protein_orig.top")
    with open(top_path, "r") as f:
        content = f.read()
    # Add the water to the topology
    # The water model is SPC-E with 884 molecules
    # The topology should have the water in the [ molecules ] section
    # Let me add it
    if "SOL" not in content:
        content = content.rstrip() + "\nSOL 884\n"
    with open(top_path, "w") as f:
        f.write(content)
    print(f"Added water to {name} topology")

print("Water added to all topologies")
