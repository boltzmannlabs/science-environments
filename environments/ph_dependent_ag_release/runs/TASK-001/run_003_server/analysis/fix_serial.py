
from pathlib import Path
lines=Path("prepared/fixed_HL.pdb").read_text().splitlines()
serial=1
new_lines=[]
for ln in lines:
    if ln.startswith("ATOM") or ln.startswith("HETATM"):
        new_lines.append(f"{ln[:5]}{serial:5d}" + ln[10:])
        serial+=1
    else:
        new_lines.append(ln)
Path("prepared/fixed_HL.pdb").write_text("\n".join(new_lines)+"\n")
print("fixed serials, total atoms:",serial-1)
