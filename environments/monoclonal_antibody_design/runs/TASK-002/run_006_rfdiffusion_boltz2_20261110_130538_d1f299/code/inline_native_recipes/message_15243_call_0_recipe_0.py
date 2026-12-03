from Bio.PDB import PDBParser, PDBIO, Structure, Model, Chain, Residue, Atom
from copy import deepcopy
from pathlib import Path
src=Path('src/task_002_pdl1_epitope_targeted_scfv_design/runs/20261113_boltzmann_only/inputs/reference/35TL.pdb')
out=Path('src/task_002_pdl1_epitope_targeted_scfv_design/runs/20261113_boltzmann_only/inputs/reference/35TL_h5_scfv_first.pdb')
parser=PDBParser(QUIET=True)
s=parser.get_structure('35TL',str(src))
new=Structure.Structure('35TL_scfv')
m=Model.Model(0); new.add(m)
c=Chain.Chain('A'); m.add(c)
new_res=1
for old_chain_id in ['B','C']:
    old=s[0][old_chain_id]
    for old_res in old:
        if old_res.id[0] != ' ':
            continue
        rid=(' ',new_res,' ')
        res=Residue.Residue(rid, old_res.resname, old_res.segid)
        for old_atom in old_res:
            atom=deepcopy(old_atom)
            res.add(atom)
        c.add(res)
        new_res += 1
io=PDBIO(); io.set_structure(new); io.save(str(out))
print(out, 'residues', new_res-1)
