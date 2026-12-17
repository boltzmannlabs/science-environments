import os, subprocess, sys, time

RUN = "/home/<original-execution-host>/srivani/Agent_Sci_Ab/08_results/pH_dependent_Antigen_release/task_001_antibody_ph_dependent_conformational_landscape/runs/run_20261123T2112Z"
GMX = "/home/<original-execution-host>/anaconda3/envs/gmxph/bin/gmx"
MDP = os.path.join(RUN, "mdp")
SYSTEMS = ["parent_ph6", "parent_ph8", "fixed_ph6", "fixed_ph8"]

def run(cmd, cwd, timeout=3600, log=None):
    r = subprocess.run(cmd, cwd=cwd, capture_output=True, text=True, timeout=timeout)
    if log:
        with open(os.path.join(cwd, log), "w") as f:
            f.write(r.stdout + "\n===STDERR===\n" + r.stderr)
    return r

def energy(logpath):
    pe = None; fmax = None
    for line in open(logpath):
        if "Potential Energy  =" in line:
            pe = line.split("=")[-1].strip()
        if "Maximum force" in line:
            fmax = line.strip()
    return pe, fmax

for name in SYSTEMS:
    d = os.path.join(RUN, "sim", name)
    t0 = time.time()
    print("=== %s ===" % name, flush=True)
    # 1. fresh clean topology (no SOL) from prepared
    run(["cp", os.path.join(RUN, "prepared", name + "_topol.top"), d + "/topol.top"], d)
    # copy chain itps if not present
    for suf in ["Protein_chain_A", "Protein_chain_B"]:
        src = os.path.join(RUN, "prepared", name + "_topol_" + suf + ".itp")
        if os.path.exists(src) and not os.path.exists(d + "/" + name + "_topol_" + suf + ".itp"):
            run(["cp", src, d], d)
    # 2. box with 1.2 nm margin
    run([GMX, "editconf", "-f", "protein.gro", "-o", "centered.gro", "-c", "-d", "1.2"], d, log="editconf.log")
    box = open(d + "/centered.gro").readlines()[-1].strip()
    # 3. solvate solute mode
    r = run([GMX, "solvate", "-cp", "centered.gro", "-cs", "spc216.gro", "-p", "topol.top", "-o", "solv.gro"], d, log="solvate.log")
    natoms = open(d + "/solv.gro").readlines()[1].strip()
    nsol = [l.strip() for l in open(d + "/topol.top") if l.startswith("SOL")]
    print("  box:", box, "| atoms:", natoms, "|", nsol, flush=True)
    # 4. EM
    r = run([GMX, "grompp", "-f", os.path.join(RUN,"mdp","em.mdp"), "-c", "solv.gro", "-p", "topol.top", "-o", "em.tpr", "-maxwarn", "5"], d, log="grompp_em.log")
    if r.returncode != 0:
        print("  EM grompp FAIL", r.stderr[-300:], flush=True); continue
    r = run([GMX, "mdrun", "-s", "em.tpr", "-deffnm", "em", "-ntomp", "8", "-ntmpi", "1"], d, log="mdrun_em.log")
    pe, fmax = energy(d + "/em.log")
    print("  EM: rc=%s PE=%s %s" % (r.returncode, pe, fmax), flush=True)
    # 5. NVT 1ns
    r = run([GMX, "grompp", "-f", os.path.join(RUN,"mdp","nvt.mdp"), "-c", "em.gro", "-p", "topol.top", "-o", "nvt.tpr", "-maxwarn", "5"], d, log="grompp_nvt.log")
    if r.returncode != 0:
        print("  NVT grompp FAIL", r.stderr[-300:], flush=True); continue
    r = run([GMX, "mdrun", "-s", "nvt.tpr", "-deffnm", "nvt", "-ntomp", "8", "-ntmpi", "1"], d, timeout=3600, log="mdrun_nvt.log")
    print("  NVT: rc=%s" % r.returncode, flush=True)
    # 6. NPT 1ns
    r = run([GMX, "grompp", "-f", os.path.join(RUN,"mdp","npt.mdp"), "-c", "nvt.gro", "-t", "nvt.cpt", "-p", "topol.top", "-o", "npt.tpr", "-maxwarn", "5"], d, log="grompp_npt.log")
    if r.returncode != 0:
        print("  NPT grompp FAIL", r.stderr[-300:], flush=True); continue
    r = run([GMX, "mdrun", "-s", "npt.tpr", "-deffnm", "npt", "-ntomp", "8", "-ntmpi", "1"], d, timeout=3600, log="mdrun_npt.log")
    print("  NPT: rc=%s  (%.0fs)" % (r.returncode, time.time()-t0), flush=True)

print("ALL SETUP+EQ COMPLETE", flush=True)
