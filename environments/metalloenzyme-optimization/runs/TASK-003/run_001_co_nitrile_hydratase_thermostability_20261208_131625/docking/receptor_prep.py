"""Prepare Vina receptor: strip protein, keep only active-site region around Co (chain A CSD111/CSO113/Co + neighbors within 20 A), pdbqt-ify."""
import os
import numpy as np
from Bio.PDB import MMCIFParser, PDBIO, Select

run=os.environ['RUN']; proc=run+'/inputs/processed'
p=MMCIFParser(QUIET=True)
s=p.get_structure('1IRE', run+'/inputs/raw/1IRE_assembly1.cif')
m=s[0]
ch={c.id:c for c in m}
# strip waters
for cid in list(ch):
    for r in list(ch[cid]):
        if r.get_resname()=='HOH': ch[cid].detach_child(r.id)

co=[a for r in ch['A'] if r.id[1]==301 for a in r][0]
cod=co.coord
# keep residues with any atom within 22 A of Co (protein + CSD/CSO/CO), rename chains single-char
keep=[]
for cid in list(ch):
    for r in list(ch[cid]):
        rn=r.get_resname()
        is_prot = r.id[0]==' '
        is_site = rn in ('CSD','CSO','CO')
        if is_prot or is_site:
            dmin=min(np.linalg.norm(a.coord-cod) for a in r)
            if dmin<=22 or is_site:
                keep.append((cid,r))
# collect residues to delete
for cid in list(ch):
    for r in list(ch[cid]):
        if (cid,r) not in keep:
            ch[cid].detach_child(r.id)
# rename chains A-2->C B-2->D
for old,new in [('A-2','C'),('B-2','D')]:
    if old in ch: ch[old].id=new
io=PDBIO(); io.set_structure(s)
io.save(proc+'/receptor_active_site.pdb')
n=sum(1 for _ in keep)
print('kept residues:', n)
