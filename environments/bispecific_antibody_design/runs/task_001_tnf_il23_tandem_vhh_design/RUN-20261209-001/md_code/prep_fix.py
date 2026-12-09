#!/usr/bin/env python3
"""PDBFixer repair + hydrogenation + disulfide (CYX) naming for one pair.

Usage: prep_fix.py <in.pdb> <out_fixed_cyx.pdb>
Steps : PDBFixer findMissingResidues/findMissingAtoms/addMissingAtoms/addMissingHydrogens(7.0)
        -> write repaired PDB
        -> detect CYS SG-SG pairs < 2.5 A (same chain) -> rename those CYS to CYX
        -> write out (pdb2gmx then reads disulfides directly; -ignh drops the added H)
Writes: <out>.report.json with repaired residue/atom accounting.
"""
import json
import math
import sys


def main():
    src, dst = sys.argv[1], sys.argv[2]
    from pdbfixer import PDBFixer
    from openmm.app import PDBFile

    fixer = PDBFixer(filename=src)
    report = {}
    fixer.findMissingResidues()
    report["missing_residue_keys"] = {str(k): v for k, v in fixer.missingResidues.items()}
    fixer.findMissingAtoms()
    report["missing_atoms"] = {k: len(v) for k, v in fixer.missingAtoms.items()} if hasattr(fixer, "missingAtoms") else {}
    fixer.addMissingAtoms()
    fixer.addMissingHydrogens(7.0)
    fixed_path = dst.replace(".pdb", "_repaired.pdb")
    with open(fixed_path, "w") as fh:
        PDBFile.writeFile(fixer.topology, fixer.positions, fh, keepIds=True)

    # --- disulfide detection + CYX renaming on the repaired PDB text ---
    atoms = []  # (serial, chain, resseq, resname, name, x, y, z, line_idx)
    with open(fixed_path) as fh:
        lines = fh.read().splitlines()
    keep = []
    for i, ln in enumerate(lines):
        if ln.startswith(("ATOM", "HETATM")):
            rec = ln[:6].strip()
            name = ln[12:16].strip()
            resname = ln[17:20].strip()
            chain = ln[21]
            resseq = int(ln[22:26])
            x, y, z = float(ln[30:38]), float(ln[38:46]), float(ln[46:54])
            keep.append(i)
            atoms.append((rec, name, resname, chain, resseq, x, y, z, i))
        else:
            keep.append(i)

    sg = [a for a in atoms if a[1] == "SG" and a[2] == "CYS"]
    dis = []
    used = set()
    for i in range(len(sg)):
        for j in range(i + 1, len(sg)):
            a, b = sg[i], sg[j]
            if a[3] != b[3]:
                continue  # same chain only
            d = math.dist(a[5:8], b[5:8])
            if d < 2.5 and id(a) not in used and id(b) not in used:
                dis.append((a, b, d))
                used.add(id(a))
                used.add(id(b))
    renames = []
    out_lines = list(lines)
    for a, b, d in dis:
        for at in (a, b):
            li = at[8]
            ln = out_lines[li]
            if ln[17:20] == "CYS":
                out_lines[li] = ln[:17] + "CYX" + ln[20:]
                renames.append({"chain": at[3], "resseq": at[4], "dist_A": round(d, 3)})
    with open(dst, "w") as fh:
        fh.write("\n".join(out_lines) + "\n")

    report["disulfides"] = dis
    report["cyx_renamed"] = renames
    report["n_disulfides"] = len(dis)
    with open(dst.replace(".pdb", ".report.json"), "w") as fh:
        json.dump(report, fh, indent=1, default=str)
    print(json.dumps({k: report[k] for k in ("n_disulfides", "cyx_renamed")}, indent=1))


if __name__ == "__main__":
    main()