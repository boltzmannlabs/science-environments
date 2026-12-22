"""TASK-003 step 1: prepare parent structure with pdbfixer (OpenMM base env)."""
import os, sys
from pdbfixer import PDBFixer
from openmm.app import PDBFile

run = os.environ['RUN']
inp = run + '/inputs/processed/parent_assembly1_protein.pdb'
out = run + '/inputs/processed/parent_fixed_h.pdb'

fixer = PDBFixer(filename=inp)
fixer.findMissingResidues()
print('missing residue keys:', list(fixer.missingResidues.keys())[:10])
fixer.findNonstandardResidues()
nonstd = sorted(set((r.name for r in fixer.topology.residues() if r.name not in
    {'ALA','ARG','ASN','ASP','CYS','GLN','GLU','GLY','HIS','ILE','LEU','LYS','MET','PHE','PRO','SER','THR','TRP','TYR','VAL','HIP','HSE','HSD','CYX','ASH','GLA','MSE'})))
print('nonstandard residues:', nonstd)
fixer.findMissingAtoms()
print('missing atom counts:', sum(len(v) for v in fixer.missingResidues.values()), 'residues with missing atoms')
fixer.addMissingAtoms()
fixer.removeHeterogens(keepWater=False)
fixer.addMissingHydrogens(7.0)
PDBFile.writeFile(fixer.topology, fixer.positions, open(out, 'w'))
print('wrote', out, 'atoms:', fixer.topology.getNumAtoms())
