import os, json
import numpy as np
from Bio.PDB import PDBParser, PDBIO

run=os.getcwd(); proc=run+'/inputs/processed'
SRC=proc+'/parent_assembly1_protein.pdb'

def prep_receptor(mutpdb, out_pdb, cutoff=35.0):
    st=PDBParser(QUIET=True).get_structure('m', mutpdb)
    m=st[0]; ch={cc.id:cc for cc in m}
    for cid in list(ch):
        for r in list(ch[cid]):
            if r.get_resname()=='HOH': ch[cid].detach_child(r.id)
    co=None
    for cid in list(ch):
        for r in ch[cid]:
            if r.get_resname()=='CO':
                co=np.array([a.coord for a in r])[0]; break
        if co is not None: break
    drop=[]
    for cid in list(ch):
        for r in list(ch[cid]):
            rn=r.get_resname()
            if r.id[0]!=' ':
                if rn=='CO': drop.append((cid,r))
                continue
            dmin=min(np.linalg.norm(a.coord-co) for a in r)
            if dmin>cutoff: drop.append((cid,r))
    for cid,r in drop: ch[cid].detach_child(r.id)
    io=PDBIO(); io.set_structure(st)
    io.save(out_pdb)
    return out_pdb

prep_receptor(SRC, proc+'/receptor_honest.pdb', cutoff=35.0)
n=sum(1 for L in open(proc+'/receptor_honest.pdb') if L.startswith(('ATOM','HETATM')))
print('parent honest receptor atoms:', n)
