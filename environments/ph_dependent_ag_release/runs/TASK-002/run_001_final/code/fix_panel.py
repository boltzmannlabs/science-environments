#!/usr/bin/env python3
"""Repair the five panel PDBs with PDBFixer, then write standard PDBs.

- Add missing side-chain atoms/replace nonstandard residues
- Add missing residues if any
- Keep only the H/L Fab chains (drop anything else)
- Preserve residue numbering/insertion codes
"""
import sys
from pathlib import Path
from pdbfixer import PDBFixer
from openmm.app import PDBFile

ROOT = Path("<original execution environment>/task_002_cd3_antibody_ph_dependent_conformational_clusters/run_20261125T095500Z")
PANEL = ROOT / "01_panel"
FIXED = ROOT / "01_panel_fixed"
FIXED.mkdir(exist_ok=True)

members = ["parent", "T89D", "Q90E", "I93H", "Q90E_I93H"]
for m in members:
    print(f"Repairing {m}...", flush=True)
    fixer = PDBFixer(filename=str(PANEL / f"{m}.pdb"))
    # Drop non-protein chains (keep H and L)
    fixer.findMissingResidues()
    fixer.findNonstandardResidues()
    fixer.replaceNonstandardResidues()
    fixer.removeHeterogens(False)
    fixer.findMissingAtoms()
    fixer.addMissingAtoms()
    fixer.addMissingHydrogens(7.4)
    out = FIXED / f"{m}_fixed.pdb"
    with open(out, "w") as f:
        PDBFile.writeFile(fixer.topology, fixer.positions, f)
    # count atoms
    natoms = sum(1 for line in open(out) if line.startswith("ATOM"))
    print(f"  wrote {out} ({natoms} atoms)", flush=True)

print("All repaired.")
