import hashlib
# Extract cognate complex H + L + B (Fab1) from 5i5k, keep numbering, ATOM only
keep = {'H','L','B'}
out_hlb, order = [], []
seen = set()
for line in open('5i5k.pdb'):
    if line.startswith('ATOM') and line[21] in keep:
        out_hlb.append(line)
        key=(line[21], line[22:27])
        if key not in seen:
            seen.add(key); order.append(key)
    elif line.startswith('TER'):
        pass
with open('stage/5i5k_HLB.pdb','w') as f:
    f.writelines(out_hlb)
    f.write('TER\nEND\n')
# counts per chain (unique residues, file order)
from collections import OrderedDict
res = OrderedDict()
for ch,rs in order:
    res.setdefault(ch, []).append(rs)
for ch, lst in res.items():
    nums = sorted(int(''.join(c for c in x if c.isdigit())) for x in lst)
    print(ch, 'residues:', len(lst), 'resSeq', nums[0], '-', nums[-1])
h = hashlib.sha256(open('stage/5i5k_HLB.pdb','rb').read()).hexdigest()
print('HLB sha256:', h)
