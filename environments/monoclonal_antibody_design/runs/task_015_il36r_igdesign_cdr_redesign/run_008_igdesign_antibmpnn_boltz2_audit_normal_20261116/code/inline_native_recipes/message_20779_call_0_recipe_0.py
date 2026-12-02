from Bio.PDB import PDBParser
from Bio.SeqUtils import seq1
from igdesign.data.structure_analysis import annotate_chain
p = PDBParser(QUIET=True)
s = p.get_structure('x', '6u6u.pdb')[0]
order = ['fwr1','cdr1','fwr2','cdr2','fwr3','cdr3','fwr4']
for cid in ['H','L']:
    ch = s[cid]
    seq = ''.join(seq1(r.get_resname()) for r in ch.get_residues() if r.id[0]==' ')
    ann = annotate_chain(seq)
    regs = ann['aa_regions']
    off = 0
    print(f"chain {cid}: variable-domain composition")
    for k in order:
        v = regs.get(k,'')
        print(f"  {k:5s} len={len(v):3d} 0-based(full-var) {off:3d}-{off+len(v)-1:3d}  {v}")
        off += len(v)
    var = ''.join(regs.get(k,'') for k in order)
    print(f"  varlen={len(var)}")
