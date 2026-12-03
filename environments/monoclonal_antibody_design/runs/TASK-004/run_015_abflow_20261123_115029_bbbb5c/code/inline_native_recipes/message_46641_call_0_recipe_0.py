# CSP output has a COMPLETE 126-residue VH with the full 19-token H3 window and original IMGT numbering restored by to_cplx.
# The struct_only model rebuilt full atoms. Extract the generated H3 sequence + geometry sanity.
NEW='/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task4_subagent/task_004_lcat_reference_fab_cdrh3_reconstruction/alternatives_without_epitope_abgen_20261124'
AA3TO1={"ALA":"A","ARG":"R","ASN":"N","ASP":"D","CYS":"C","GLN":"Q","GLU":"E","GLY":"G","HIS":"H","ILE":"I","LEU":"L","LYS":"K","MET":"M","PHE":"F","PRO":"P","SER":"S","THR":"T","TRP":"W","TYR":"Y","VAL":"V"}
H3=['105','106','107','108','109','110','111','111A','111B','111C','112C','112B','112A','112','113','114','115','116','117']
import numpy as np
def parse(path):
    atoms=[]
    for l in open(path):
        if l.startswith('ATOM'):
            atoms.append((l[21],l[22:27].strip(),l[12:16].strip(),l[17:20].strip(),np.array([float(l[30:38]),float(l[38:46]),float(l[46:54])])))
    return atoms
gen=parse(NEW+'/runs/s7_csp/smoke/5bv7.pdb')
seen={}
for a in gen:
    if a[0]=='C' and a[1] in H3: seen.setdefault(a[1],a[3])
h3seq=''.join(AA3TO1.get(seen.get(k,'XXX'),'X') for k in H3)
print('CSP-generated H3 sequence:',h3seq,len(h3seq))
# CA chain geometry
cas={a[1]:a[4] for a in gen if a[0]=='C' and a[1] in H3 and a[2]=='CA'}
ks=[k for k in H3 if k in cas]
d=[np.linalg.norm(cas[ks[i+1]]-cas[ks[i]]) for i in range(len(ks)-1)]
print('H3 CA-CA min/max: %.2f/%.2f'%(min(d),max(d)))
# framework displacement vs bridge input (C/B non-H3)
ori=parse(NEW+'/runs/s7_csp/smoke/5bv7_original.pdb')
H3set=set(H3)
ofw={(a[0],a[1],a[2]):a[4] for a in ori if not (a[0]=='C' and a[1] in H3set)}
gfw={(a[0],a[1],a[2]):a[4] for a in gen if not (a[0]=='C' and a[1] in H3set)}
common=[k for k in ofw if k in gfw]
disp=np.array([np.linalg.norm(ofw[k]-gfw[k]) for k in common])
print('framework atoms compared:',len(common),'max disp: %.2f A'%disp.max(),'mean: %.3f'%disp.mean(),'moved>1A:',int((disp>1).sum()))
# antigen displacement
ag_o={ (a[2],):a[4] for a in ori if a[0]=='A'}
ag_g={ (a[2],):a[4] for a in gen if a[0]=='A'}
# quick min-dist antigen moved? use CA only count via list lengths
print('antigen atoms:',len(ag_o),len(ag_g))
