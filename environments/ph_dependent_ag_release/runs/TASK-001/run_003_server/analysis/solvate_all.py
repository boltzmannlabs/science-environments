
import os
import subprocess
import pexpect

RUN_DIR = "/home/<original-execution-host>/srivani/Agent_Sci_Ab/08_results/pH_dependent_Antigen_release/task_001_antibody_ph_dependent_conformational_landscape/runs/run_20261123T2112Z"
GMX = "/home/<original-execution-host>/anaconda3/envs/gmxph/bin/gmx"
SIMS = ["parent_ph6", "parent_ph8", "fixed_ph6", "fixed_ph8"]

for name in SIMS:
    sim_dir = os.path.join(RUN_DIR, "sim", name)
    # Step 1: Center the protein in a 3.0 nm box
    cmd = [GMX, "editconf", "-f", "protein.gro", "-o", "centered.gro", "-c", "-box", "3.0", "3.0", "3.0"]
    result = subprocess.run(cmd, cwd=sim_dir, capture_output=True, text=True, timeout=300)
    print(f"{name} editconf: {'OK' if result.returncode == 0 else 'FAIL'}")
    
    # Step 2: Reset topology to original (no water)
    top_src = f"{RUN_DIR}/prepared/{name}_topol.top"
    subprocess.run(["cp", top_src, os.path.join(sim_dir, "protein_orig.top")], timeout=30)
    
    # Step 3: Solvate (adds water to topology)
    cmd = [GMX, "solvate", "-p", "protein_orig.top", "-o", "solvated.gro", "-cs", "spc216.gro", "-box", "3.0", "3.0", "3.0"]
    result = subprocess.run(cmd, cwd=sim_dir, capture_output=True, text=True, timeout=300)
    print(f"{name} solvate: {'OK' if result.returncode == 0 else 'FAIL'}")
    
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
        f.write(f" {total}\n")
        for line in p_lines[2:-1]:
            f.write(line)
        for line in w_lines[2:-1]:
            f.write(line)
        f.write(p_lines[-1])
    print(f"{name} combined: {p_atoms} + {w_atoms} = {total}")
    
    # Step 5: grompp
    cmd = [GMX, "grompp", "-f", f"{RUN_DIR}/mdp/minimization.mdp", "-c", "combined.gro", "-p", "protein_orig.top", "-o", "solvated.tpr", "-maxwarn", "5"]
    result = subprocess.run(cmd, cwd=sim_dir, capture_output=True, text=True, timeout=300)
    print(f"{name} grompp: {'OK' if result.returncode == 0 else 'FAIL'}")
    if result.returncode != 0:
        print(f"  error: {result.stderr[-300:]}")
        continue
    
    # Step 6: genion
    genion_cmd = f"{GMX} genion -s solvated.tpr -o ions.gro -p protein_orig.top -neutral -conc 0.15"
    child = pexpect.spawn(genion_cmd, cwd=sim_dir, timeout=300, encoding="utf-8")
    idx = child.expect(["Select a group", "name the group", pexpect.EOF, pexpect.TIMEOUT], timeout=120)
    if idx == 0:
        child.sendline("SOL")
        idx2 = child.expect(["name the group", pexpect.EOF, pexpect.TIMEOUT], timeout=60)
        if idx2 == 0:
            child.sendline("NA CL")
    child.wait()
    print(f"{name} genion: {'OK' if child.exitstatus == 0 else 'FAIL'}")

print("All solvation complete")
