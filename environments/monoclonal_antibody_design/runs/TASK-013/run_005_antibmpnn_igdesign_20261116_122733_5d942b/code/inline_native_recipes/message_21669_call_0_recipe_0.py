import math, json
three2one = {'ALA':'A','ARG':'R','ASN':'N','ASP':'D','CYS':'C','GLN':'Q','GLU':'E','GLY':'G','HIS':'H','ILE':'I','LEU':'L','LYS':'K','MET':'M','PHE':'F','PRO':'P','SER':'S','THR':'T','TRP':'W','TYR':'Y','VAL':'V'}
ca, order = {}, {}
for line in open('stage/5i5k_HLB.pdb'):
    if line.startswith('ATOM') and line[12:16].strip()=='CA':
        ch = line[21]
        if line[17:20].strip() not in three2one: continue
        ca.setdefault(ch, []).append((float(line[30:38]),float(line[38:46]),float(line[46:54])))
        order.setdefault(ch, []).append(line[22:27].strip())
ranked = sorted(((min(math.dist(xyz,q) for q in ca['H']+ca['L']), i) for i,xyz in enumerate(ca['B'])))
sel = sorted(i for d,i in ranked[:200])
print("200 closest B residues: idx", sel[0], "-", sel[-1], "| max dist", round(ranked[199][0],2), "| resSeq", order['B'][sel[0]], "-", order['B'][sel[-1]])
json.dump({"indices_200closest": sel, "interface_10A": json.load(open('stage/ag_interface.json'))["indices"]}, open('stage/ag_crop.json','w'))
print("tokens total:", 122+107+200)
