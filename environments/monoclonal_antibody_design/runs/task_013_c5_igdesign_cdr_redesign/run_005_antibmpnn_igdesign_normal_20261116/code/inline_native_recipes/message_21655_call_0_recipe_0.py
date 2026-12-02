import math, json
# CA coords per chain in file order
three2one = {'ALA':'A','ARG':'R','ASN':'N','ASP':'D','CYS':'C','GLN':'Q','GLU':'E','GLY':'G','HIS':'H','ILE':'I','LEU':'L','LYS':'K','MET':'M','PHE':'F','PRO':'P','SER':'S','THR':'T','TRP':'W','TYR':'Y','VAL':'V'}
ca = {}
order = {}
for line in open('stage/5i5k_HLB.pdb'):
    if line.startswith('ATOM') and line[12:16].strip()=='CA':
        ch = line[21]
        if line[17:20].strip() not in three2one: continue
        ca.setdefault(ch, []).append((float(line[30:38]),float(line[38:46]),float(line[46:54])))
        order.setdefault(ch, []).append(line[22:27].strip())
# interface: antigen residues (chain B) with any CA within 10 A of H or L CA
iface = []
for i,(xyz,rn) in enumerate(zip(ca['B'], order['B'])):
    d = min(math.dist(xyz, q) for q in ca['H']+ca['L'])
    if d < 10.0:
        iface.append((i, rn, round(d,2)))
print("B interface residues (idx-in-B, resSeq, minDist):", len(iface))
print("resSeq range:", iface[0][1], "-", iface[-1][1])
idxs = [i for i,_,_ in iface]
print("min/max idx:", min(idxs), max(idxs), "contiguous window:", max(idxs)-min(idxs)+1 == len(idxs))
print("idxs:", idxs)
json.dump({"indices": idxs, "resseqs": [r for _,r,_ in iface], "distances": [d for _,_,d in iface]}, open('stage/ag_interface.json','w'), indent=1)
