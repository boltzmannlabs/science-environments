aa3to1 = {'ALA':'A','ARG':'R','ASN':'N','ASP':'D','CYS':'C','GLN':'Q','GLU':'E','GLY':'G','HIS':'H','ILE':'I','LEU':'L','LYS':'K','MET':'M','PHE':'F','PRO':'P','SER':'S','THR':'T','TRP':'W','TYR':'Y','VAL':'V'}
# altloc check
alt = {}
for line in open('5ggs.pdb'):
    if line.startswith('ATOM'):
        a = line[16]
        alt[a] = alt.get(a, 0) + 1
print('altloc counts:', alt)
# CA distances chain C to chain Z
import math
ca = {}
for line in open('5ggs.pdb'):
    if line.startswith('ATOM') and line[12:16].strip()=='CA' and line[17:20].strip() in aa3to1 and line[16]==' ':
        ca.setdefault(line[21], {})[int(line[22:26])] = (float(line[30:38]), float(line[38:46]), float(line[46:54]))
d = min(math.dist(p, q) for p in ca['C'].values() for q in ca['Z'].values())
print('min CA C-Z:', round(d,2))
# residue counts without altloc
for c in ca: print(c, len(ca[c]))
