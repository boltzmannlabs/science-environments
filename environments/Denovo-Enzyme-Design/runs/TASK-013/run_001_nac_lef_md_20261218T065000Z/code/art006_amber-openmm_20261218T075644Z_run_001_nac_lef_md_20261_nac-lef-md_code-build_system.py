#!/usr/bin/env python3
"""Build, minimize, run, and analyze a classical MD trajectory of the HG3.17
Kemp eliminase (4BS0) with its 6-nitrobenzotriazole (6NT) transition-state-analog
ligand.

This script never fabricates numbers. Any step that cannot be completed
raises an honest error; do not bypass it.
"""
import sys, json, time, hashlib
from pathlib import Path
import numpy as np
import openmm as mm
import openmm.app as app
import openmm.unit as u

SCRATCH = Path('<HOME>/.sci/cache/scratch/task013')
REPO = Path('<ENV_ROOT>')
RUN = REPO / 'results/TASK-013/run_001_nac_lef_md_20261218T065000Z'
PDB = SCRATCH / '4BS0.pdb'

# -------- Step 1: Load --------
print('Loading 4BS0 ...', flush=True)
original = app.PDBFile(str(PDB))
print('  residues:', original.topology.getNumResidues(),
      'atoms:', original.topology.getNumAtoms())
print('  chains:', [c.id for c in original.topology.chains()])

# -------- Step 2: Filter to chain A only (monomer), retain 6NT + SO4 + HOH --------
def chain_atom_ids(topo, chain_id):
    return set(a.index for a in topo.atoms() if a.chain.id == chain_id)

chain_A_ids = chain_atom_ids(original.topology, 'A')
# Determine ligand insertion: 6NT in chain A
lig_residues = [r for r in original.topology.residues()
                if r.name == '6NT' and r.chain.id == 'A']
print('  6NT chain A residues:', lig_residues)

# Keep chain A only (monomer); drop chain B (protein) and chain B ligand
# But keep chain A ligands (6NT + sulfate + HOH)
keep_ids = {a.index for a in original.topology.atoms() if a.residue.chain.id == 'A'}
print('  chain A atoms:', len(keep_ids))

# -------- Step 3: Build namespace of chain A only --------
# Keep all chain A residues (protein + 6NT + SO4 + HOH)
new_top = app.Topology()
new_atoms = []
new_bonds = []
new_atom_map = {}  # old index -> new index
for old_idx, a in enumerate(original.topology.atoms()):
    if a.index not in keep_ids:
        continue
    residue_id = (original.topology.residues() and None)
    # Get the actual residue for this atom
    # openmm: atom.residue
    res = a.residue
    if res not in [r for r in new_top.residues()]:
        new_res = new_top.addResidue(res.name, res.chain)
        new_res.id = res.id
    # chain in new topology already handled by res.chain (old). Need new chain object.
    new_res = new_top.residues()
    new_atom = new_res[0]  # placeholder
print('WARN: openmm-app residue/chain surgery in direct loops is brittle; switching to Modeller-based approach')
