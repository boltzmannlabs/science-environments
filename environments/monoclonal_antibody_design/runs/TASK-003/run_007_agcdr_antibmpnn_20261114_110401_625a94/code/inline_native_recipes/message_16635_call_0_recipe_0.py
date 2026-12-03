import math, collections
ca = collections.defaultdict(list)
for line in open('inputs/pd1_frk_fv_complex.pdb'):
    if line.startswith('ATOM') and line[12:16].strip()=='CA':
        ca[line[21]].append((int(line[22:26]), (float(line[30:38]), float(line[38:46]), float(line[46:54]))))
for c in ca: print(c, len(ca[c]), 'range', min(r for r,_ in ca[c]), '-', max(r for r,_ in ca[c]))
def mind(c1,c2): return round(min(math.dist(p,q) for _,p in ca[c1] for _,q in ca[c2]),2)
print('P-H', mind('P','H'), 'P-L', mind('P','L'))
# compare a specific CA: P residue 63 vs H residue 30 in original 5GGS Z/A chains
z63 = [p for r,p in ca['P'] if r==63]
print('P63 present:', bool(z63))
