import json, hashlib, os, math
R='/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task4_subagent/task_004_lcat_reference_fab_cdrh3_reconstruction'
MASK=R+'/runs/s0_masked_input/masked_5bv7_cdrh3_masked.pdb'
D=R+'/runs/s2_epitope'
os.makedirs(D,exist_ok=True)
def sha(p): return hashlib.sha256(open(p,'rb').read()).hexdigest()
lines=open(MASK).read().splitlines(keepends=True)
def parse(lines,chains):
    out=[]
    for l in lines:
        if l.startswith('ATOM'):
            ch=l[21]
            if ch in chains:
                el=l[76:78].strip() or l[12:16].strip()[0]
                out.append((ch,l[23:27].strip(),l[27].strip(),l[17:20].strip(),el,float(l[30:38]),float(l[38:46]),float(l[46:54])))
    return out
ab=parse(lines,{'C','B'}); ag=parse(lines,{'A'})
CUT=10.0
sel=set()
for a in ag:
    for b in ab:
        d2=(a[5]-b[5])**2+(a[6]-b[6])**2+(a[7]-b[7])**2
        if d2<=CUT*CUT: sel.add((a[1],a[2])); break
sel_sorted=sorted(sel,key=lambda t:(int(t[0]),t[1]))
epitope=['A:'+t[0]+(t[1] if t[1] else '') for t in sel_sorted]
print('epitope residues:',len(epitope))
print(epitope)
json.dump({'derivation':'antigen chain-A residues with any heavy atom within %.1f A of any antibody (C+B) atom in the MASKED input; H3 window absent by construction'%CUT,
 'cutoff_A':CUT,'source':'masked input sha '+sha(MASK),'script':'s2 derive (this record)',
 'epitope_residues':epitope,'count':len(epitope),'format':'A:<num>[icode] original PDB numbering (dataset chain A = original numbering)'},
 open(D+'/epitope_masked_proximity.json','w'),indent=1)
print('written',D+'/epitope_masked_proximity.json')
