from Bio.PDB import PDBParser
s=PDBParser(QUIET=True).get_structure("x","$E/inputs/prepared/$f.pdb")
for ch in s[0]:
    res=[r.id[1] for r in ch if r.id[0]==" "]
    print(f"  chain {ch.id}: n={len(res)} range {min(res)}-{max(res)}")
