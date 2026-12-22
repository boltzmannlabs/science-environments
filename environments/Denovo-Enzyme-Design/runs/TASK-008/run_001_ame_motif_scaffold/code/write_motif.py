from Bio.PDB import PDBParser
from Bio.PDB.PDBIO import PDBIO
from Bio.PDB.Structure import Structure
from Bio.PDB.Model import Model
from Bio.PDB.Chain import Chain
from Bio.PDB.Residue import Residue
from Bio.PDB.Atom import Atom

MOTIF = {57, 102, 195}

p = PDBParser(QUIET=True)
s = p.get_structure('1ACB', 'inputs/raw/1ACB.pdb')
chain_in = s[0]['E']
chain_out = Chain('E')
for r in chain_in:
    if r.id[0] == ' ' and r.id[1] in MOTIF:
        new_r = Residue((' ', r.id[1], r.id[2]), r.resname, '')
        serial = 1
        for a in r:
            new_a = Atom(a.name, a.coord, a.bfactor, a.occupancy, ' ', a.name, serial, a.element or a.name[0])
            serial += 1
            new_r.add(new_a)
        chain_out.add(new_r)
model = Model(0)
model.add(chain_out)
structure = Structure('motif')
structure.add(model)
io = PDBIO()
io.set_structure(structure)
with open('inputs/raw/motif_1ACB_H57_D102_S195.pdb', 'w') as f:
    io.save(f)
print(open('inputs/raw/motif_1ACB_H57_D102_S195.pdb').read())
