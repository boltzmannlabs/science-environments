#!/usr/bin/env python3
"""Reusable PDBFixer-based complex preparation for bispecific antibody MD.

Repairs a Boltz-2 (or other) predicted complex: missing residues/atoms,
nonstandard residues, hydrogens at pH 7. Writes a GROMACS-ready PDB.

Usage:
    python prep_complex.py <input.pdb> <output.pdb> [--ph 7.0]

Requires: pdbfixer + openmm (conda env with both installed).
"""
import argparse
import os
import sys


def fix_pdb(input_pdb: str, output_pdb: str, ph: float = 7.0) -> dict:
    from pdbfixer import PDBFixer
    from openmm.app import PDBFile

    fixer = PDBFixer(filename=input_pdb)
    fixer.findMissingResidues()
    fixer.findNonstandardResidues()
    fixer.replaceNonstandardResidues()
    fixer.findMissingAtoms()
    fixer.addMissingAtoms()
    fixer.addMissingHydrogens(ph)

    os.makedirs(os.path.dirname(output_pdb) or ".", exist_ok=True)
    PDBFile.writeFile(fixer.topology, fixer.positions, open(output_pdb, "w"))
    return {
        "input": input_pdb,
        "output": output_pdb,
        "residues": fixer.topology.getNumResidues(),
        "atoms": fixer.topology.getNumAtoms(),
        "ph": ph,
    }


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("input_pdb")
    ap.add_argument("output_pdb")
    ap.add_argument("--ph", type=float, default=7.0)
    args = ap.parse_args()
    info = fix_pdb(args.input_pdb, args.output_pdb, args.ph)
    print(f"fixed PDB written: {info['output']} "
          f"(residues: {info['residues']}, atoms: {info['atoms']}, pH: {info['ph']})")
    return 0


if __name__ == "__main__":
    sys.exit(main())