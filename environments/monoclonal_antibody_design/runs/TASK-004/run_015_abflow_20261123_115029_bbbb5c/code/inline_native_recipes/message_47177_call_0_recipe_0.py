# Confirmed: the accepted prior input used SEQUENTIAL numbering, no insertion codes. The service's parser
# chokes on IMGT icodes ('-' in its sequence representation). Repair: renumber the fold's chains sequentially
# (A antigen 1..377, B light 378.., C heavy ..) preserving order; then H3 window positions recomputed.
import json, os
NEW='/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task4_subagent/task_004_lcat_reference_fab_cdrh3_reconstruction/alternatives_without_epitope_abgen_20261124'
src=NEW+'/runs/s7_csp/smoke/5bv7.pdb'
dst=NEW+'/runs/s7_csp/smoke/5bv7_seqnumbered.pdb'
H3={'105','106','107','108','109','110','111','111A','111B','111C','112C','112B','112A','112','113','114','115','116','117'}
# renumber sequentially per chain in file order
counter={}
mapping={}
out=[]
for l in open(src):
    if l.startswith('ATOM'):
        ch=l[21]; key=(ch,l[22:27].strip())
        if key not in counter:
            counter[key]=None
        if key not in mapping:
            mapping[key]=len([k for k in mapping if k[0]==ch])+1
        num=mapping[key]
        out.append(l[:22]+f'{num:4d} '+l[27:])
    else:
        out.append(l)
open(dst,'w').writelines(out)
import hashlib
def sha(p): return hashlib.sha256(open(p,'rb').read()).hexdigest()
print('written:',dst,'sha:',sha(dst))
# H3 positions in chain C sequential numbering
corder=[]
for l in open(dst):
    if l.startswith('ATOM') and l[21]=='C':
        k=l[22:27].strip()
        if k not in corder: corder.append(k)
# need original key mapping: rebuild by reading src keys in order
srckeys=[]
for l in open(src):
    if l.startswith('ATOM') and l[21]=='C':
        k=l[22:27].strip()
        if k not in srckeys: srckeys.append(k)
pos=[i+1 for i,k in enumerate(srckeys) if k in H3]
print('chain C residues:',len(corder),'H3 window positions:',pos)
