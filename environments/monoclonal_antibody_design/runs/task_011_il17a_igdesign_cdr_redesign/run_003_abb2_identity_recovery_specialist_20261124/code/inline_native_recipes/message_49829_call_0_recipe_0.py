import json
T2O = {'ALA':'A','ARG':'R','ASN':'N','ASP':'D','CYS':'C','GLN':'Q','GLU':'E','GLY':'G','HIS':'H','ILE':'I','LEU':'L','LYS':'K','MET':'M','PHE':'F','PRO':'P','SER':'S','THR':'T','TRP':'W','TYR':'Y','VAL':'V'}
def seqof(f,ch):
    s=[];seen=set()
    for l in open(f):
        if l.startswith('ATOM') and l[21]==ch:
            r=l[17:20].strip()
            if r in T2O:
                rn=l[22:27]
                if rn not in seen: seen.add(rn); s.append(T2O[r])
    return ''.join(s)
panel=json.load(open('results/raw/boltz2_panel.json'))
for p in panel['panel']:
    m=seqof(f"results/structures/{p['id']}.pdb",'A')
    if m!=p['vh']:
        print(p['id'],"VH MISMATCH")
        print("  model:",m[96:112])
        print("  panel:",p['vh'][96:112])
