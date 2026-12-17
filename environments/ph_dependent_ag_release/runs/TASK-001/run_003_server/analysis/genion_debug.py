
import pexpect
cmd = "/home/<original-execution-host>/anaconda3/envs/gmxph/bin/gmx genion -s solvated.tpr -o ions.gro -p protein_orig.top -neutral -conc 0.15"
child = pexpect.spawn(cmd, cwd="/home/<original-execution-host>/srivani/Agent_Sci_Ab/08_results/pH_dependent_Antigen_release/task_001_antibody_ph_dependent_conformational_landscape/runs/run_20261123T2112Z/sim/parent_ph6", timeout=60, encoding="utf-8")
try:
    idx = child.expect([pexpect.EOF, pexpect.TIMEOUT], timeout=30)
    if idx == 0:
        print("Output:", child.before)
except pexpect.TIMEOUT:
    print("TIMEOUT")
    print("Output so far:", child.before)
child.close()
print("exit:", child.exitstatus)
