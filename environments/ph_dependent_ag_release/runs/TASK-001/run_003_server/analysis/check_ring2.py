
from pathlib import Path
import math
lines=Path("prepared/ph6/fixed_HL_ph6.pdb").read_text().splitlines()
coords={}
for ln in lines:
    if ln.startswith("ATOM") and ln[21]=="L" and int(ln[22:26])==89 and ln[17:20].strip()=="HIS":
        atom=ln[12:16].strip()
        coords[atom]=(float(ln[30:38]),float(ln[38:46]),float(ln[46:54]))
# Check ring: CG1-ND1-NE1-CE1-CD2-NE2-CG1
pairs=[("CB","CG1"),("CG1","ND1"),("ND1","NE1"),("NE1","CE1"),("CE1","CD2"),("CD2","NE2"),("NE2","CG1")]
for a,b in pairs:
    if a in coords and b in coords:
        d=math.dist(coords[a],coords[b])
        print(a+"-"+b+": %.3f" % d)
