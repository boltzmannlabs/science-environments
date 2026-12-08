
import os

RUN_DIR = "/home/<original-execution-host>/srivani/Agent_Sci_Ab/08_results/pH_dependent_Antigen_release/task_001_antibody_ph_dependent_conformational_landscape/runs/run_20261123T2112Z"
SIMS = ["parent_ph6", "parent_ph8", "fixed_ph6", "fixed_ph8"]

for name in SIMS:
    sim_dir = os.path.join(RUN_DIR, "sim", name)
    # Read the protein coordinates
    with open(os.path.join(sim_dir, "centered.gro")) as f:
        protein_lines = f.readlines()
    # Read the water coordinates
    with open(os.path.join(sim_dir, "solvated.gro")) as f:
        water_lines = f.readlines()
    # The water file has a header and a box size
    # The protein file has a header and a box size
    # I need to combine them
    # The protein file has the protein coordinates
    # The water file has the water coordinates
    # I need to combine them into a single file
    # The box size should be from the protein file
    # The atom count should be the sum of the protein and water atom counts
    protein_atoms = int(protein_lines[1].strip())
    water_atoms = int(water_lines[1].strip())
    total_atoms = protein_atoms + water_atoms
    # Write the combined file
    with open(os.path.join(sim_dir, "combined.gro"), "w") as f:
        f.write("Combined protein and water\n")
        f.write(f" {total_atoms}\n")
        # Write the protein atoms
        for line in protein_lines[2:-1]:
            f.write(line)
        # Write the water atoms
        for line in water_lines[2:-1]:
            f.write(line)
        # Write the box size
        f.write(protein_lines[-1])
    print(f"Combined {name}: {protein_atoms} protein + {water_atoms} water = {total_atoms} atoms")

print("Combination complete")
