import json, glob, numpy as np, os, hashlib
R='/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task4_subagent/task_004_lcat_reference_fab_cdrh3_reconstruction/alternatives_without_epitope_abgen_20261124/benchmark_recovery_20261126T050919Z'
H3=['105','106','107','108','109','110','111','111A','111B','111C','112C','112B','112A','112','113','114','115','116','117']
AA1={'ALA':'A','ARG':'R','ASN':'N','ASP':'D','CYS':'C','GLN':'Q','GLU':'E','GLY':'G','HIS':'H','ILE':'I','LEU':'L','LYS':'K','MET':'M','PHE':'F','PRO':'P','SER':'S','THR':'T','TRP':'W','TYR':'Y','VAL':'V'}
mods=sorted(glob.glob(R+'/runs/s8_fullatom_candidates/5bv7_csp_h3_*.pdb'))
mods=[p for p in mods if '_original' not in p]
print('n mod pdbs:',len(mods))
def parse(p):
    out=[]
    for l in open(p):
        if l.startswith('ATOM'):
            out.append((l[21],l[22:27].strip(),l[12:16].strip(),l[17:20].strip(),np.array([float(l[30:38]),float(l[38:46]),float(l[46:54])])))
    return out
rows=[]; h3cas=[]
for p in mods:
    at=parse(p)
    chains={a[0] for a in at}
    h3res={}
    for a in at:
        if a[0]=='C' and a[1] in H3: h3res.setdefault(a[1],a[3])
    seq=''.join(AA1.get(h3res.get(k,'XXX'),'X') for k in H3)
    cas={a[1]:a[4] for a in at if a[0]=='C' and a[1] in H3 and a[2]=='CA'}
    d=[np.linalg.norm(cas[H3[i+1]]-cas[H3[i]]) for i in range(len(H3)-1)]
    # sidechain presence: non-GLY residues should have CB+ atoms in H3
    atoms_per_res={}
    for a in at:
        if a[0]=='C' and a[1] in H3: atoms_per_res.setdefault(a[1],set()).add(a[2])
    sc_res=sum(1 for k,v in atoms_per_res.items() if len(v)>4)
    rows.append({'pdb':os.path.basename(p),'seq':seq,'chains':sorted(chains),'n_ca':len(cas),
                 'ca_min':round(float(min(d)),2),'ca_max':round(float(max(d)),2),
                 'sidechain_res':sc_res,'hetatm':sum(1 for l in open(p) if l.startswith('HETATM'))})
    h3cas.append(np.array([cas[k] for k in H3]))
# pairwise H3-CA RMSD (identity alignment by token) across candidates
D=[]
for i in range(len(h3cas)):
    for j in range(i+1,len(h3cas)):
        D.append(float(np.sqrt(((h3cas[i]-h3cas[j])**2).sum(1).mean())))
print('H3 seq examples:',rows[0]['seq'],'|',rows[1]['seq'])
print('chains ok:',all(r['chains']==['A','B','C'] for r in rows))
print('all 19 H3 CA:',all(r['n_ca']==19 for r in rows))
print('CA spacing range overall: %.2f-%.2f'%(min(r['ca_min'] for r in rows),max(r['ca_max'] for r in rows)))
print('sidechain residues (min/med):',min(r['sidechain_res'] for r in rows),np.median([r['sidechain_res'] for r in rows]))
print('HETATM total:',sum(r['hetatm'] for r in rows))
print('pairwise H3 RMSD: min %.3f median %.3f max %.3f distinct>0.5A: %d/%d'%(min(D),np.median(D),max(D),sum(1 for d in D if d>0.5),len(D)))
