
from pathlib import Path
lines = Path("prepared/fixed_HL_repaired.pdb").read_text().splitlines()
# HISE atoms (OPLS-AA): N H CA HA CB HB2 HB3 CG ND1 HE1 CD2 NE2 CE1 O C
# HID atoms (OPLS-AA): N H CA HA CB HB2 HB3 CG1 HG11 HG12 ND1 NE1 CE1 CD2 HE2 O C
# The problem: the fixed PDB has both HID and HIE atoms for the engineered His.
# I need to keep only the HISE set (since pdb2gmx selected HISE).
# HISE atoms to keep: N, H, CA, HA, CB, HB2, HB3, CG, ND1, HE1, CD2, NE2, CE1, O, C
# Atoms to remove: CG1, HG11, HG12, NE1, HD2, HD1, HB1
hise_atoms = {"N","H","CA","HA","CB","HB2","HB3","CG","ND1","HE1","CD2","NE2","CE1","O","C"}
new_lines = []
removed = 0
for ln in lines:
    if ln.startswith("ATOM") and ln[17:20].strip() == "HIS":
        atom = ln[12:16].strip()
        if atom not in hise_atoms:
            removed += 1
            continue
    new_lines.append(ln)
Path("prepared/fixed_HL_repaired_clean.pdb").write_text("\n".join(new_lines)+"\n")
print(f"Removed {removed} extra His atoms. Total lines: {len(new_lines)}")
# Verify
with open("prepared/fixed_HL_repaired_clean.pdb") as f:
    lines = f.readlines()
from collections import defaultdict
res_atoms = defaultdict(set)
for l in lines:
    if l.startswith("ATOM") and l[17:20].strip() == "HIS":
        pos = int(l[22:26])
        res_atoms[pos].add(l[12:16].strip())
for pos in sorted(res_atoms):
    print(f"HIS {pos}: {len(res_atoms[pos])} atoms: {sorted(res_atoms[pos])}")
