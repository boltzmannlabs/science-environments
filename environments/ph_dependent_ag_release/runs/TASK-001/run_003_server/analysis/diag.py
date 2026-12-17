
from pathlib import Path
pdb=Path("inputs/parent_HL.pdb").read_text()
lines=pdb.splitlines()
# Find all atoms of L89
atoms=[ln for ln in lines if ln.startswith("ATOM") and ln[21]=="L" and int(ln[22:26])==89]
print("L89 atoms:", len(atoms))
for a in atoms:
    print(a[12:16].strip(), a[17:20].strip())
# Check: does the script's logic find CB?
for ln in lines:
    if ln.startswith("ATOM") and ln[21]=="L" and int(ln[22:26])==89 and ln[12:16].strip()=="CB":
        print("CB line:", ln[:60])
        break
