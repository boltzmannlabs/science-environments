ROOT = "/home/boltzmann10/agent_scientist_boltpro_tols_scitenist_modify/science-environments/environments/antibody_design/results/task_014_fxi_igdesign_cdr_redesign"
pdb = f"{ROOT}/boltz2_structures/reference/boltz_pdb/1_model_0.pdb"
from collections import Counter
names = Counter()
seen = set()
for line in open(pdb):
    if line.startswith("ATOM") or line.startswith("HETATM"):
        resi = line[22:27].strip()
        key = (line[21:22], resi)
        if line[12:16].strip() == "CA" and key not in seen:
            seen.add(key)
            names[line[17:20].strip()] += 1
print(names)
# show first 6 residue names of chain A
first = []
seen = set()
for line in open(pdb):
    if line.startswith("ATOM") and line[21:22] == "A" and line[12:16].strip() == "CA":
        resi = line[22:27].strip()
        if resi not in seen:
            seen.add(resi)
            first.append((resi, line[17:20].strip()))
print(first[:8])