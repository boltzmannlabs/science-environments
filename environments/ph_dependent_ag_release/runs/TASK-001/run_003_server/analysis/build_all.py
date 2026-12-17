import os, subprocess, time, hashlib, json

RUN = "/home/<original-execution-host>/srivani/Agent_Sci_Ab/08_results/pH_dependent_Antigen_release/task_001_antibody_ph_dependent_conformational_landscape/runs/run_20261123T2112Z"
GMX = "/home/<original-execution-host>/anaconda3/envs/gmxph/bin/gmx"
SYSTEMS = ["parent_ph6", "parent_ph8", "fixed_ph6", "fixed_ph8"]

def run(cmd, cwd, timeout=3600):
    return subprocess.run(cmd, cwd=cwd, capture_output=True, text=True, timeout=timeout)

# 1. Inspect pH structure differences
P = os.path.join(RUN, "prepared")
print("=== INPUT STRUCTURE SUMMARY ===")
for n in SYSTEMS:
    pdb = os.path.join(P, n + ".pdb")
    if os.path.exists(pdb):
        his = set()
        nat = 0
        for line in open(pdb):
            if line.startswith("ATOM"):
                nat += 1
                if " HIS " in line:
                    his.add((line[21], line[22:26].strip()))
        print(n, "atoms=", nat, "nHIS=", len(his))

# 2. Check what differs between ph6 and ph8 (protonation states via residue names)
def resid_names(pdb):
    d = {}
    for line in open(pdb):
        if line.startswith("ATOM") and line[12:16].strip() in ("CA","N"):
            key = (line[21], line[22:26].strip())
            d[key] = line[17:20].strip()
    return d
p6 = resid_names(os.path.join(P,"parent_ph6.pdb"))
p8 = resid_names(os.path.join(P,"parent_ph8.pdb"))
diffs = [(k, p6.get(k), p8.get(k)) for k in set(p6)|set(p8) if p6.get(k)!=p8.get(k)]
print("ph6 vs ph8 residue-name diffs (first 40):", sorted(diffs)[:40])

# 3. Full EM+solvate for the 3 missing systems
MDP_EM = os.path.join(RUN,"mdp","em.mdp")
for name in SYSTEMS:
    d = os.path.join(RUN,"sim",name)
    if os.path.exists(os.path.join(d,"em.gro")):
        print(name, "EM already done, skip")
        continue
    print("=== Building", name, "===", flush=True)
    run(["cp", os.path.join(P,name+"_topol.top"), os.path.join(d,"topol.top")], d)
    for suf in ["Protein_chain_A","Protein_chain_B"]:
        src = os.path.join(P, name+"_topol_"+suf+".itp")
        dst = os.path.join(d, name+"_topol_"+suf+".itp")
        if os.path.exists(src) and not os.path.exists(dst):
            run(["cp",src,dst],d)
    r = run([GMX,"editconf","-f","protein.gro","-o","centered.gro","-c","-d","1.2"],d)
    r = run([GMX,"solvate","-cp","centered.gro","-cs","spc216.gro","-p","topol.top","-o","solv.gro"],d)
    natoms = open(os.path.join(d,"solv.gro")).readlines()[1].strip()
    nsol = [l.strip() for l in open(os.path.join(d,"topol.top")) if l.startswith("SOL")]
    r = run([GMX,"grompp","-f",MDP_EM,"-c","solv.gro","-p","topol.top","-o","em.tpr","-maxwarn","5"],d)
    if r.returncode!=0:
        print(name,"grompp FAIL",r.stderr[-300:],flush=True); continue
    r = run([GMX,"mdrun","-s","em.tpr","-deffnm","em","-ntomp","8","-ntmpi","1"],d)
    pe=None; fmax=None
    for line in open(os.path.join(d,"em.log")):
        if "Potential Energy  =" in line: pe=line.split("=")[-1].strip()
        if "Maximum force" in line: fmax=line.strip()
    print(name,"atoms",natoms,nsol,"EM rc",r.returncode,"PE",pe,fmax,flush=True)
print("BUILD COMPLETE", flush=True)
