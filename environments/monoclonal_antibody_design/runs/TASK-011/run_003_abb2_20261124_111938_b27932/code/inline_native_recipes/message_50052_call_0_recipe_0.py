# Even local 25-residue windows fit at 9-14 A. That's impossible for a correct prediction of the same fold.
# Suspect: the returned model is NOT the same fold / possibly a different sequence entirely (checked: identical).
# OR the model PDB has coordinates in a different unit or duplicated residues.
# Inspect the model file directly.
lines=[l for l in open('results/structures/native_reference.pdb') if l.startswith('ATOM')]
print("total ATOM:", len(lines))
print(lines[0]); print(lines[1]); print(lines[2])
# residue count per chain and per-residue atom count distribution
from collections import Counter
c=Counter((l[21],l[22:27]) for l in lines)
print("chains:", Counter(k[0] for k in c))
atoms=Counter(c.values())
print("atoms/residue distribution:", dict(atoms))
# check for duplicate CA per residue
ca=Counter((l[21],l[22:27]) for l in lines if l[12:16].strip()=='CA')
print("CA dups:", [k for k,v in ca.items() if v>1][:5])
# models (MODEL records)?
print("MODEL lines:", sum(1 for l in open('results/structures/native_reference.pdb') if l.startswith('MODEL')))
