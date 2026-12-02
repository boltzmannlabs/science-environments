import hashlib
three2one = {'ALA':'A','ARG':'R','ASN':'N','ASP':'D','CYS':'C','GLN':'Q','GLU':'E','GLY':'G','HIS':'H','ILE':'I','LEU':'L','LYS':'K','MET':'M','PHE':'F','PRO':'P','SER':'S','THR':'T','TRP':'W','TYR':'Y','VAL':'V'}
one2three = {v:k for k,v in three2one.items()}
from collections import OrderedDict
atoms = [l for l in open('stage/5i5k_HLB.pdb') if l.startswith('ATOM')]
seqs = OrderedDict()
for l in atoms:
    ch = l[21]; rn = l[17:20].strip()
    if rn not in three2one: continue
    seqs.setdefault(ch, OrderedDict())[l[22:27].strip()] = rn
out = []
for ch in 'HLB':  # deterministic order
    s = ''.join(three2one[rn] for rn in seqs[ch].values())
    threes = [one2three[c] for c in s]
    for i in range(0, len(s), 13):
        chunk = threes[i:i+13]
        out.append(f"SEQRES {i//13+1:4d} {ch} {len(s):5d}  " + ' '.join(f'{t:>3s}' for t in chunk).ljust(52) + '\n')
with open('stage/5i5k_HLB.pdb','w') as f:
    f.writelines(out)
    f.writelines(atoms)
    f.write('TER\nEND\n')
print('sha256:', hashlib.sha256(open('stage/5i5k_HLB.pdb','rb').read()).hexdigest())
for ch in 'HLB': print(ch, len(seqs[ch]), 'residues')
