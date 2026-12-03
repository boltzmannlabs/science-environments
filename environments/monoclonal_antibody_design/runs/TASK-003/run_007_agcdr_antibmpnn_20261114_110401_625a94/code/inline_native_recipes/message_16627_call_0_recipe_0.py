import math
aa3to1 = {'ALA':'A','ARG':'R','ASN':'N','ASP':'D','CYS':'C','GLN':'Q','GLU':'E','GLY':'G','HIS':'H','ILE':'I','LEU':'L','LYS':'K','MET':'M','PHE':'F','PRO':'P','SER':'S','THR':'T','TRP':'W','TYR':'Y','VAL':'V'}
ca = {}
for line in open('5ggs.pdb'):
    if line.startswith('ATOM') and line[12:16].strip()=='CA' and line[17:20].strip() in aa3to1:
        ca.setdefault(line[21], {})[int(line[22:26])] = (float(line[30:38]), float(line[38:46]), float(line[46:54]))
def mind(c1,c2): return round(min(math.dist(p,q) for p in ca[c1].values() for q in ca[c2].values()),2)
for fab in [('A','B'),('C','D')]:
    for pd1 in ['Y','Z']:
        print(f'Fab {fab} vs PD-1 {pd1}:', mind(fab[0],pd1), mind(fab[1],pd1))
