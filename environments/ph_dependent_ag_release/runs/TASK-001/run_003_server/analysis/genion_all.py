
import os
import pexpect

RUN_DIR = "/home/<original-execution-host>/srivani/Agent_Sci_Ab/08_results/pH_dependent_Antigen_release/task_001_antibody_ph_dependent_conformational_landscape/runs/run_20261123T2112Z"
GMX = "/home/<original-execution-host>/anaconda3/envs/gmxph/bin/gmx"
SIMS = ["parent_ph6", "parent_ph8", "fixed_ph6", "fixed_ph8"]

for name in SIMS:
    sim_dir = os.path.join(RUN_DIR, "sim", name)
    genion_cmd = f"{GMX} genion -s solvated.tpr -o ions.gro -p protein_orig.top -neutral -conc 0.15"
    child = pexpect.spawn(genion_cmd, cwd=sim_dir, timeout=300, encoding="utf-8")
    # genion asks: "Which group do you want to neutralize?" or "Select a group"
    # Then: "What is the name of the ion to add?"
    try:
        idx = child.expect(["Select a group", "Which group", "name the group", "group to neutralize", pexpect.EOF, pexpect.TIMEOUT], timeout=120)
        if idx in (0, 1, 3):
            child.sendline("SOL")
            idx2 = child.expect(["name the group", "What is the name", pexpect.EOF, pexpect.TIMEOUT], timeout=60)
            if idx2 in (0, 1):
                child.sendline("NA CL")
        child.wait()
        print(f"{name} genion exit: {child.exitstatus}")
    except pexpect.TIMEOUT:
        print(f"{name} genion TIMEOUT")
        child.close()

print("Genion complete")
