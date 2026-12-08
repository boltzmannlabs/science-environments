
from pathlib import Path
import math
pdb=Path("inputs/parent_HL.pdb").read_text()
lines=pdb.splitlines()
# Find L89 CB
for ln in lines:
    if ln.startswith("ATOM") and ln[21]=="L" and int(ln[22:26])==89 and ln[12:16].strip()=="CB":
        print("CB found:", repr(ln[10:20]))
        # Replace residue name at 15:18
        new_ln=ln[:15]+"HIS"+ln[18:]
        print("new:", repr(new_ln[10:20]))
        break
