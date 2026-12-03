# Diagnose: compare modeled seq vs panel vh for top1
import json
T2O = {'ALA':'A','ARG':'R','ASN':'N','ASP':'D','CYS':'C','GLN':'Q','GLU':'E','GLY':'G','HIS':'H','ILE':'I','LEU':'L','LYS':'K','MET':'M','PHE':'F','PRO':'P','SER':'S','THR':'T','TRP':'W','TYR':'Y','VAL':'V'}
seq=[]
seen=set()
for l in open('results/structures/igdesign_hcdr3_top1.pdb'):
    if l.startswith('ATOM'):
        ch,rn=l[21],l[22:27]
        if ch!='A': continue
        r=l[17:20].strip()
        if r in T2O and rn not in seen:
            seen.add(rn); seq.append(T2O[r])
ms=''.join(seq)
panel=json.load(open('results/raw/boltz2_panel.json'))
vh=[p for p in panel['panel'] if p['id']=='igdesign_hcdr3_top1'][0]['vh']
print("len model:",len(ms),"len panel:",len(vh))
for i,(a,b) in enumerate(zip(ms,vh)):
    if a!=b: print("diff at",i+1,a,b)
