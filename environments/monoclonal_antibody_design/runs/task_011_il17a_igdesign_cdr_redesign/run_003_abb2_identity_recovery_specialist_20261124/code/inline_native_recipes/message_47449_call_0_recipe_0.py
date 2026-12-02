# Contact analysis: heavy-atom contacts between Fab(H,L) and IL-17F chains F,G
import itertools
def atoms(ch, limit=None):
    out=[]
    for l in open('6ppg.pdb'):
        if l.startswith('ATOM') and l[21]==ch:
            resn=l[17:20].strip()
            if resn in ('ALA','ARG','ASN','ASP','CYS','GLN','GLU','GLY','HIS','ILE','LEU','LYS','MET','PHE','PRO','SER','THR','TRP','TYR','VAL'):
                x,y,z=float(l[30:38]),float(l[38:46]),float(l[46:54])
                out.append((l[22:27].strip(),resn,x,y,z))
    return out
fab={c:atoms(c) for c in 'HL'}
ag={c:atoms(c) for c in 'FG'}
for agc in 'FG':
    for fabc in 'HL':
        n=0; residues=set()
        for (r1,n1,x1,y1,z1),(r2,n2,x2,y2,z2) in itertools.product(fab[fabc],ag[agc]):
            d2=(x1-x2)**2+(y1-y2)**2+(z1-z2)**2
            if d2<25.0:  # 5 A
                n+=1; residues.add((fabc,r1))
        print(f"Fab {fabc} vs Ag {agc}: {n} atom pairs <5A, {len(residues)} Fab residues in contact")
