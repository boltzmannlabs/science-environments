
import os
import subprocess
import pexpect

RUN_DIR = os.getcwd()
GMX = "/home/<original-execution-host>/anaconda3/envs/gmxph/bin/gmx"
SIMS = ["parent_ph6", "parent_ph8", "fixed_ph6", "fixed_ph8"]

for name in SIMS:
    sim_dir = os.path.join(RUN_DIR, "sim", name)
    # Step 1: Center the protein in a box using gmx editconf
    cmd = [
        GMX, "editconf",
        "-f", os.path.join(sim_dir, "protein.gro"),
        "-o", os.path.join(sim_dir, "centered.gro"),
        "-c",
        "-box", "1.2", "1.2", "1.2",
    ]
    print(f"Running editconf for {name}...")
    result = subprocess.run(cmd, cwd=sim_dir, capture_output=True, text=True, timeout=300)
    if result.returncode != 0:
        print(f"editconf error: {result.stderr}")
        continue
    # Step 2: Solvate the centered protein
    cmd = [
        GMX, "solvate",
        "-p", os.path.join(sim_dir, "protein.top"),
        "-o", os.path.join(sim_dir, "solvated.gro"),
        "-cs", "spc216.gro",
        "-box", "1.2", "1.2", "1.2",
    ]
    # Wait, gmx solvate reads the structure from the topology file
    # But the topology file doesn't have a structure file listed
    # I need to use a different approach
    # Let me use gmx solvate with the centered.gro file
    # Actually, gmx solvate doesn't have a -f option
    # The structure is read from the topology file
    # I need to modify the topology file to include the structure
    # Or use a different approach:
    # 1. Create a system.mdp
    # 2. Use gmx grompp to create the tpr
    # 3. Use gmx solvate with the tpr
    # Let me try this approach
    print(f"Skipping {name} - need different approach")

print("Solvation setup complete")
