
from pathlib import Path
pdb=Path("prepared/fixed_HL.pdb").read_text()
for ln in pdb.splitlines():
    if ln.startswith("ATOM") and ln[21]=="L" and int(ln[22:26])==89 and ln[17:20].strip()=="HIS":
        print(ln)
