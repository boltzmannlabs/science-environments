import os
import subprocess
import pexpect

RUN_DIR = "/home/<original-execution-host>/srivani/Agent_Sci_Ab/08_results/pH_dependent_Antigen_release/task_001_antibody_ph_dependent_conformational_landscape/runs/run_20261123T2112Z"
GMX = "/home/<original-execution-host>/anaconda3/envs/gmxph/bin/gmx"
SIMS = ["parent_ph6", "parent_ph8", "fixed_ph6", "fixed_ph8"]

for name in SIMS:
    sim_dir = os.path.join(RUN_DIR, "sim", name)
    # Step 1: Center the protein in a box (3.0 nm)
    cmd = [
        GMX, "editconf",
        "-f", os.path.join(sim_dir, "protein.gro"),
        "-o", os.path.join(sim_dir, "centered.gro"),
        "-c",
        "-box", "3.0", "3.0", "3.0",
    ]
    print(f"Running editconf for {name}...")
    result = subprocess.run(cmd, cwd=sim_dir, capture_output=True, text=True, timeout=300)
    if result.returncode != 0:
        print(f"editconf error: {result.stderr}")
        continue

    # Step 2: Solvate the centered protein
    cmd = [
        GMX, "solvate",
        "-p", os.path.join(sim_dir, "protein_orig.top"),
        "-o", os.path.join(sim_dir, "solvated.gro"),
        "-cs", "spc216.gro",
        "-box", "3.0", "3.0", "3.0",
    ]
    print(f"Running solvate for {name}...")
    result = subprocess.run(cmd, cwd=sim_dir, capture_output=True, text=True, timeout=300)
    if result.returncode != 0:
        print(f"solvate error: {result.stderr[-500:]}")
        continue

    # Step 3: Combine the protein and water
    with open(os.path.join(sim_dir, "centered.gro")) as f:
        protein_lines = f.readlines()
    with open(os.path.join(sim_dir, "solvated.gro")) as f:
        water_lines = f.readlines()
    protein_atoms = int(protein_lines[1].strip())
    water_atoms = int(water_lines[1].strip())
    total_atoms = protein_atoms + water_atoms
    with open(os.path.join(sim_dir, "combined.gro"), "w") as f:
        f.write("Combined protein and water\n")
        f.write(f" {total_atoms}\n")
        for line in protein_lines[2:-1]:
            f.write(line)
        for line in water_lines[2:-1]:
            f.write(line)
        f.write(protein_lines[-1])
    print(f"Combined {name}: {protein_atoms} protein + {water_atoms} water = {total_atoms} atoms")

    # Step 4: Create a tpr file for the solvated system
    cmd_tpr2 = [
        GMX, "grompp",
        "-f", os.path.join(RUN_DIR, "mdp", "minimization.mdp"),
        "-c", os.path.join(sim_dir, "combined.gro"),
        "-p", os.path.join(sim_dir, "protein_orig.top"),
        "-o", os.path.join(sim_dir, "solvated.tpr"),
        "-maxwarn", "5",
    ]
    print(f"Running grompp for solvated {name}...")
    result = subprocess.run(cmd_tpr2, cwd=sim_dir, capture_output=True, text=True, timeout=300)
    if result.returncode != 0:
        print(f"grompp error: {result.stderr[-500:]}")
        continue

    # Step 5: Add ions using genion
    genion_cmd = f"{GMX} genion -s solvated.tpr -o ions.gro -p protein_orig.top -neutral -conc 0.15"
    child = pexpect.spawn(genion_cmd, cwd=sim_dir, timeout=300, encoding="utf-8")
    idx = child.expect(["Select a group", "name the group", pexpect.EOF, pexpect.TIMEOUT], timeout=120)
    if idx == 0:
        child.sendline("SOL")
        idx2 = child.expect(["name the group", pexpect.EOF, pexpect.TIMEOUT], timeout=60)
        if idx2 == 0:
            child.sendline("NA CL")
    child.wait()
    print(f"genion exit: {child.exitstatus}")
    if child.exitstatus != 0:
        print(f"genion failed for {name}")

print("Solvation complete")
