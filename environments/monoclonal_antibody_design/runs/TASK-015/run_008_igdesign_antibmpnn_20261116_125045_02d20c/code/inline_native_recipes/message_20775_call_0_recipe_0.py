from Bio.PDB import PDBParser
from Bio.SeqUtils import seq1
from igdesign.utils.annotator import annotate_chain
p = PDBParser(QUIET=True)
s = p.get_structure('x', '6u6u.pdb')[0]
for cid in ['H','L']:
    ch = s[cid]
    seq = ''.join(seq1(r.get_resname()) for r in ch.get_residues() if r.id[0]==' ')
    ann = annotate_chain(seq)
    regs = ann['aa_regions']
    var = ''.join(regs[k] for k in ['fwr1','cdr1','fwr2','cdr2','fwr3','cdr3','fwr4'] if k in regs)
    print(f"chain {cid} varlen={len(var)}")
    for k in ['fwr1','cdr1','fwr2','cdr2','fwr3','cdr3','fwr4']:
        v = regs.get(k,'')
        off = 0
        for kk in ['fwr1','cdr1','fwr2','cdr2','fwr3','cdr3','fwr4']:
            if kk==k: break
            off += len(regs.get(kk,''))
        print(f"  {k:5s} len={len(v):3d} 0-based {off}-{off+len(v)-1}  {v}")
