
import os
import subprocess

RUN_DIR = "/home/<original-execution-host>/srivani/Agent_Sci_Ab/08_results/pH_dependent_Antigen_release/task_001_antibody_ph_dependent_conformational_landscape/runs/run_20261123T2112Z"
GMX = "/home/<original-execution-host>/anaconda3/envs/gmxph/bin/gmx"
SIMS = ["parent_ph6", "parent_ph8", "fixed_ph6", "fixed_ph8"]

for name in SIMS:
    sim_dir = os.path.join(RUN_DIR, "sim", name)
    # Step 1: Reset topology to original (no water, no ions)
    top_src = os.path.join(RUN_DIR, "prepared", name + "_topol.top")
    subprocess.run(["cp", top_src, os.path.join(sim_dir, "protein_orig.top")], timeout=30)

    # Step 2: Center the protein in a 4.0 nm box
    cmd = [GMX, "editconf", "-f", "protein.gro", "-o", "centered.gro", "-c", "-box", "4.0", "4.0", "4.0"]
    result = subprocess.run(cmd, cwd=sim_dir, capture_output=True, text=True, timeout=300)
    print(name + " editconf: " + ("OK" if result.returncode == 0 else "FAIL"))

    # Step 3: Solvate (adds water to topology)
    cmd = [GMX, "solvate", "-p", "protein_orig.top", "-o", "solvated.gro", "-cs", "spc216.gro", "-box", "4.0", "4.0", "4.0"]
    result = subprocess.run(cmd, cwd=sim_dir, capture_output=True, text=True, timeout=300)
    print(name + " solvate: " + ("OK" if result.returncode == 0 else "FAIL"))

    # Step 4: Combine protein and water coordinates
    with open(os.path.join(sim_dir, "centered.gro")) as f:
        p_lines = f.readlines()
    with open(os.path.join(sim_dir, "solvated.gro")) as f:
        w_lines = f.readlines()
    p_atoms = int(p_lines[1].strip())
    w_atoms = int(w_lines[1].strip())
    total = p_atoms + w_atoms
    with open(os.path.join(sim_dir, "combined.gro"), "w") as f:
        f.write("Combined protein and water\n")
        f.write(" " + str(total) + "\n")
        for line in p_lines[2:-1]:
            f.write(line)
        for line in w_lines[2:-1]:
            f.write(line)
        f.write(p_lines[-1])
    print(name + " combined: " + str(p_atoms) + " + " + str(w_atoms) + " = " + str(total))

    # Step 5: grompp
    cmd = [GMX, "grompp", "-f", os.path.join(RUN_DIR, "mdp", "minimization.mdp"), "-c", "combined.gro", "-p", "protein_orig.top", "-o", "solvated.tpr", "-maxwarn", "5"]
    result = subprocess.run(cmd, cwd=sim_dir, capture_output=True, text=True, timeout=300)
    print(name + " grompp: " + ("OK" if result.returncode == 0 else "FAIL"))
    if result.returncode != 0:
        print("  error: " + result.stderr[-300:])
        continue

    # Step 6: genion with -neutral only
    genion_cmd = 'printf "SOL\nNA CL\n" | ' + GMX + ' genion -s solvated.tpr -o ions.gro -p protein_orig.top -neutral'
    result = subprocess.run(genion_cmd, cwd=sim_dir, shell=True, capture_output=True, text=True, timeout=300)
    print(name + " genion: " + ("OK" if result.returncode == 0 else "FAIL"))
    if result.returncode != 0:
        print("  error: " + result.stderr[-300:])

print("All solvation complete")
