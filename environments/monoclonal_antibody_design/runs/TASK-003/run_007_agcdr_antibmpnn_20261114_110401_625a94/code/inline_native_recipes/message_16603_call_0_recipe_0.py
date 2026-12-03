import math
aa3to1 = {'ALA':'A','ARG':'R','ASN':'N','ASP':'D','CYS':'C','GLN':'Q','GLU':'E','GLY':'G','HIS':'H','ILE':'I','LEU':'L','LYS':'K','MET':'M','PHE':'F','PRO':'P','SER':'S','THR':'T','TRP':'W','TYR':'Y','VAL':'V'}
ca = {}
for line in open('5ggs.pdb'):
    if line.startswith('ATOM') and line[13:15]=='CA' and line[17:20].strip() in aa3to1:
        ch, resi = line[21], int(line[22:26])
        ca.setdefault(ch, []).append((resi, float(line[30:38]), float(line[38:46]), float(line[46:54])))
print({c: (min(r for r,_,_,_ in v), max(r for r,_,_,_ in v), len(v)) for c, v in ca.items()})
def mind(c1, c2):
    return min(math.dist(p[1:], q[1:]) for p in ca[c1] for q in ca[c2])
print('Y-A:', round(mind('Y','A'),2), 'Y-B:', round(mind('Y','B'),2), 'Y-C:', round(mind('Y','C'),2), 'Y-D:', round(mind('Y','D'),2))
# which residues of A contact Y?
best=[]
for r,x,y,z in ca['A']:
    d=min(math.dist((x,y,z),q[1:]) for q in ca['Y'])
    best.append((d,r))
best.sort()
print('closest A residues to Y:', best[:8])
