
from pathlib import Path
import math
lines=Path("inputs/parent_HL.pdb").read_text().splitlines()
# Add missing atoms to ILE2
# OPLS-AA ILE: N CA C O CB CG1 CG2 CD
ILE={"CG1":(0.804,1.397,0.457),"CG2":(0.092,-0.235,-1.450),"CD":(1.007,-1.584,-1.098)}
cb_coords=None
for ln in lines:
    if ln.startswith("ATOM") and ln[21]=="L" and int(ln[22:26])==2 and ln[17:20].strip()=="ILE" and ln[12:16].strip()=="CB":
        cb_coords=(float(ln[30:38]),float(ln[38:46]),float(ln[46:54]))
        break
if cb_coords is None:
    print("CB not found")
    exit(1)
new_lines=[]
for ln in lines:
    new_lines.append(ln)
    if ln.startswith("ATOM") and ln[21]=="L" and int(ln[22:26])==2 and ln[17:20].strip()=="ILE" and ln[12:16].strip()=="CB":
        for aname,(dx,dy,dz) in ILE.items():
            px=cb_coords[0]+dx; py=cb_coords[1]+dy; pz=cb_coords[2]+dz
            nl=ln[:12]+aname.ljust(5)+ln[17:20]+ln[20:]
            nl=nl[:30]+f"{px:8.3f}"+f"{py:8.3f}"+f"{pz:8.3f}"+nl[54:]
            new_lines.append(nl)
Path("inputs/parent_HL_repaired.pdb").write_text("\n".join(new_lines)+"\n")
print("added ILE2 atoms, total lines:",len(new_lines))
