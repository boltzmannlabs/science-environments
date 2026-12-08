
from pathlib import Path
import math
pdb=Path("inputs/parent_HL.pdb").read_text()
lines=pdb.splitlines()
EDITS={("H",108):"HIS",("L",89):"HIS",("L",91):"HIS"}
# Extract template His from L189 (epsilon tautomer: CG ND1 CD2 CE1 NE2)
template={}
for ln in lines:
    if ln.startswith("ATOM") and ln[21]=="L" and int(ln[22:26])==189 and ln[17:20].strip()=="HIS":
        atom=ln[12:16].strip()
        template[atom]=(float(ln[30:38]),float(ln[38:46]),float(ln[46:54]))
cb_t=template["CB"]
# Add NE1: for epsilon tautomer, NE1 is at the position that completes the ring
# CG-ND1-NE1-CE1-CD2-NE2-CG
# NE1 is roughly at the position where ND1 and CE1 meet
nd1=template["ND1"]; ce1=template["CE1"]
# NE1 is approximately at the midpoint, offset by ~1.33 Å perpendicular
mx=(nd1[0]+ce1[0])/2; my=(nd1[1]+ce1[1])/2; mz=(nd1[2]+ce1[2])/2
# Offset direction: perpendicular to ND1-CE1 bond
dx=ce1[0]-nd1[0]; dy=ce1[1]-nd1[1]; dz=ce1[2]-nd1[2]
dn=math.sqrt(dx**2+dy**2+dz**2)
# Perpendicular in the ring plane (z=0 for template)
px=-dy/dn; py=dx/dn; pz=0
ne1=(mx+px*1.0,my+py*1.0,mz)
template["NE1"]=ne1
# Rename CG to CG1
template["CG1"]=template.pop("CG")
ca_coords={}
for (ch,rn) in EDITS:
    for ln in lines:
        if ln.startswith("ATOM") and ln[21]==ch and int(ln[22:26])==rn and ln[12:16].strip()=="CA":
            ca_coords[(ch,rn)]=(float(ln[30:38]),float(ln[38:46]),float(ln[46:54]))
new_lines=[]
for ln in lines:
    if ln.startswith("ATOM") and ln[21] in ("H","L"):
        ch=ln[21]; rn=int(ln[22:26])
        if (ch,rn) in EDITS:
            new3=EDITS[(ch,rn)]
            atom=ln[12:16].strip()
            if atom in ("N","CA","C","O","CB"):
                new_lines.append(ln[:17]+new3.ljust(3)+ln[20:])
                if atom=="CB":
                    cb=(float(ln[30:38]),float(ln[38:46]),float(ln[46:54]))
                    tx=cb[0]-cb_t[0]; ty=cb[1]-cb_t[1]; tz=cb[2]-cb_t[2]
                    for aname,(ax,ay,az) in template.items():
                        if aname in ("N","CA","C","O","CB"): continue
                        px=ax+tx; py=ay+ty; pz=az+tz
                        nl=ln[:12]+aname.ljust(5)+new3.ljust(3)+ln[20:]
                        nl=nl[:30]+f"{px:8.3f}"+f"{py:8.3f}"+f"{pz:8.3f}"+nl[54:]
                        new_lines.append(nl)
                continue
            continue
    new_lines.append(ln)
Path("prepared/fixed_HL.pdb").write_text("\n".join(new_lines)+"\n")
for (ch,rn),new3 in EDITS.items():
    names=set()
    for ln in new_lines:
        if ln.startswith("ATOM") and ln[21]==ch and int(ln[22:26])==rn and ln[17:20].strip()==new3:
            names.add(ln[12:16].strip())
    print(ch,rn,sorted(names))
