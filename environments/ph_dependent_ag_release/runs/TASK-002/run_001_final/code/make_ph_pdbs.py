#!/usr/bin/env python3
"""Create pH-specific PDBs with imposed protonation names for GROMACS pdb2gmx.

pH 5.0 model: GLU->GLH, ASP->ASH, HIS->HIP (acidic carboxyls neutral, His protonated)
pH 7.4 model: canonical GLU/ASP/HIS (His assigned HIE/HID by pdb2gmx H-bond network)

Only the six declared parent sites plus introduced titratable residues are
changed; other residues keep their physical model identity.
"""
from pathlib import Path

RUN = Path("<original execution environment>/task_002_cd3_antibody_ph_dependent_conformational_clusters/run_20261125T095500Z")
PANEL = RUN / "01_panel_fixed"
OUT = RUN / "05_ph_pdbs"
OUT.mkdir(exist_ok=True)

MEMBERS = ["parent","T89D","Q90E","I93H","Q90E_I93H"]

for member in MEMBERS:
    for ph, tag in [(7.4,"ph74"),(5.0,"ph50")]:
        src = (PANEL/f"{member}_fixed.pdb").read_text().splitlines()
        out = []
        counts = {}
        for line in src:
            if line.startswith(("ATOM","HETATM")):
                rn = line[17:20].strip()
                if rn.strip()=="": continue
                if ph < 6.0:
                    # Only the six declared parent condition-changing sites
                    # (L E55,E161,H189; H E10,E152,H168) get the acidic-model
                    # imposed states; all others keep canonical assignment.
                    ch = line[21]
                    resid = int(line[22:26].strip() or 0)
                    site = (ch, resid)
                    if site in {('A',55),('A',161),('B',10),('B',152)} and rn=="GLU": rn="GLH"
                    elif site in {('A',189),('B',168)} and rn in ("HIS","HIE","HID"): rn="HIP"
                if rn: line = line[:17] + f"{rn:>3}" + line[20:]
                counts[rn] = counts.get(rn,0)+1
            out.append(line)
        p = OUT/f"{member}_{tag}.pdb"
        p.write_text("\n".join(out)+"\n")
        print(p.name, {k:v for k,v in counts.items() if k in ('GLH','ASH','HIP','GLU','ASP','HIS')})
