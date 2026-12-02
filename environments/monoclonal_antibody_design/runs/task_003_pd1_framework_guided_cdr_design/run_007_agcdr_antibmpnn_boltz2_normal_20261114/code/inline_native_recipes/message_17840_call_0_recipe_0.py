import json, math
# chains: A=PD-1(102), B=VH(117), C=VL(108) expected
aa3to1 = {'ALA':'A','ARG':'R','ASN':'N','ASP':'D','CYS':'C','GLN':'Q','GLU':'E','GLY':'G','HIS':'H','ILE':'I','LEU':'L','LYS':'K','MET':'M','PHE':'F','PRO':'P','SER':'S','THR':'T','TRP':'W','TYR':'Y','VAL':'V'}
res = {}
for line in open('2_model_0.pdb'):
    if line.startswith('ATOM') and line[17:20].strip() in aa3to1:
        ch, resi, at = line[21], int(line[22:26]), line[12:16].strip()
        res.setdefault((ch,resi), {})[at] = (float(line[30:38]), float(line[38:46]), float(line[46:54]))
chains = sorted(set(c for c,_ in res))
print('chains:', [(c, sum(1 for (cc,_) in res if cc==c)) for c in chains])
def dist(a,b): return math.dist(a,b)
# interface: any heavy atom PD-1(A) vs VH/VL within 5A
iface_pd1 = {}
for (c1,r1), a1 in res.items():
    if c1 != chains[0]: continue
    for (c2,r2), a2 in res.items():
        if c2 not in (chains[1], chains[2]): continue
        for at1, p1 in a1.items():
            for at2, p2 in a2.items():
                if dist(p1,p2) < 5.0:
                    iface_pd1.setdefault(r1, set()).add((c2, r2, at1, at2))
print('PD-1 residues contacted (any atom <5A):', sorted(iface_pd1))
# count contacts per antibody chain
n_ab = sum(1 for (c,_) in res if c != chains[0])
print('contacts:', sum(len(v) for v in iface_pd1.values()), '| Ab residues in contact:', len({(c2,r2) for v in iface_pd1.values() for (c2,r2,_,_) in v}))
# epitope overlap with PD-L1 interface set (63-84,124-134)
pdl1_set = set(list(range(63,85))+list(range(124,135)))
hit = sorted(set(iface_pd1) & pdl1_set)
print('overlap with PD-L1-binding surface (numbering=UniProt):', hit, f'({len(hit)} residues)')
