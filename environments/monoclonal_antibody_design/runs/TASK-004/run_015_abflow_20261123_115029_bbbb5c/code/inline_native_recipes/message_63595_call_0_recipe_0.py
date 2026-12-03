# Inspect co-design output: 1 deterministic design (setup_seed(2023)); check H3 sequence AND geometry.
import json, numpy as np
R='/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task4_subagent/task_004_lcat_reference_fab_cdrh3_reconstruction/alternatives_without_epitope_abgen_20261124/benchmark_recovery_20261126T050919Z'
H3=['105','106','107','108','109','110','111','111A','111B','111C','112C','112B','112A','112','113','114','115','116','117']
AA1={'ALA':'A','ARG':'R','ASN':'N','ASP':'D','CYS':'C','GLN':'Q','GLU':'E','GLY':'G','HIS':'H','ILE':'I','LEU':'L','LYS':'K','MET':'M','PHE':'F','PRO':'P','SER':'S','THR':'T','TRP':'W','TYR':'Y','VAL':'V'}
def parse(p):
    out=[]
    for l in open(p):
        if l.startswith('ATOM'): out.append((l[21],l[22:27].strip(),l[12:16].strip(),l[17:20].strip(),np.array([float(l[30:38]),float(l[38:46]),float(l[46:54])])))
    return out
g=parse(R+'/runs/s10_codesign/out/5bv7.pdb')
seen={}
for a in g:
    if a[0]=='C' and a[1] in H3: seen.setdefault(a[1],a[3])
seq=''.join(AA1.get(seen.get(k,'XXX'),'X') for k in H3)
cas={a[1]:a[4] for a in g if a[0]=='C' and a[1] in H3 and a[2]=='CA'}
steps=np.linalg.norm(np.diff(np.array([cas[k] for k in H3]),axis=0),axis=1)
print('co-design H3:',seq)
print('CA-CA min/max: %.2f/%.2f'%(steps.min(),steps.max()),'bonds<2.5A:',int((steps<2.5).sum()))
print('chains:',sorted({a[0] for a in g}),'HETATM:',sum(1 for l in open(R+'/runs/s10_codesign/out/5bv7.pdb') if l.startswith('HETATM')))
