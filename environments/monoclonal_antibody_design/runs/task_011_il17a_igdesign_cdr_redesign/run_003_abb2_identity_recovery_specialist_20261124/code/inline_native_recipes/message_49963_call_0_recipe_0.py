# Check chain naming/lengths in boltz2 output and reference numbering assumption
def probe(f):
    chains={}
    for l in open(f):
        if l.startswith('ATOM'):
            ch=l[21]
            rn=l[22:27]
            chains.setdefault(ch,set()).add(rn)
    return {c:len(v) for c,v in chains.items()}
print("boltz native:", probe('results/structures/native_reference.pdb'))
print("ref 6ppg H/L counts:", probe('inputs/6ppg.pdb').get('H'), probe('inputs/6ppg.pdb').get('L'))
# Check the FIRST residues numbering of boltz chain A
for l in open('results/structures/native_reference.pdb'):
    if l.startswith('ATOM') and l[21]=='A':
        print("first A atom resnum:", repr(l[22:27]), l[17:20]); break
for l in open('inputs/6ppg.pdb'):
    if l.startswith('ATOM') and l[21]=='H':
        print("first H atom resnum:", repr(l[22:27]), l[17:20]); break
