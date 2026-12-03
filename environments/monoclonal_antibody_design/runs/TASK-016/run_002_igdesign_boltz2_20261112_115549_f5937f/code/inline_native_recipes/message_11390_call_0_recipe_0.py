import re
from collections import OrderedDict
seqs = {}
with open('5J13.pdb') as f:
    for line in f:
        if not line.startswith('ATOM'): continue
        if not line[12:16].strip().startswith('CA'): continue
        ci = line[21]
        resn = line[17:20].strip()
        rnum = int(line[22:26])
        # one-letter
        three2one = {'ALA':'A','ARG':'R','ASN':'N','ASP':'D','CYS':'C','GLN':'Q','GLU':'E','GLY':'G','HIS':'H','ILE':'I','LEU':'L','LYS':'K','MET':'M','PHE':'F','PRO':'P','SER':'S','THR':'T','TRP':'W','TYR':'Y','VAL':'V'}
        aa = three2one.get(resn, 'X')
        seqs.setdefault(ci, OrderedDict())[rnum] = (aa, resn)
for ci in sorted(seqs):
    d = seqs[ci]
    s = ''.join(v[0] for v in d.values())
    print(f"=== chain {ci} ({len(s)} aa) ===")
    print(s)
    # show any non-standard
    weird = [(k,v[1]) for k,v in d.items() if v[0]=='X']
    if weird: print("non-standard:", weird[:10])
with open('5J13_sequences.txt','w') as f:
    for ci in sorted(seqs):
        d = seqs[ci]
        f.write(f">5J13_chain{ci}\n{''.join(v[0] for v in d.values())}\n")
