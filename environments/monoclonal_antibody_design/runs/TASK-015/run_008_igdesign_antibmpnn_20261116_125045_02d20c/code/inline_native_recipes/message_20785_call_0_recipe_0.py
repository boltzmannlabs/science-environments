from Bio.PDB import PDBParser
from Bio.SeqUtils import seq1
from igdesign.data.structure_analysis import annotate_chain
p = PDBParser(QUIET=True)
s = p.get_structure('x', '6u6u.pdb')[0]
order = ['imgt_fwr1','imgt_cdr1','imgt_fwr2','imgt_cdr2','imgt_fwr3','imgt_cdr3','imgt_fwr4']
for cid in ['H','L']:
    ch = s[cid]
    seq = ''.join(seq1(r.get_resname()) for r in ch.get_residues() if r.id[0]==' ')
    ann = annotate_chain(seq)
    regs = ann['aa_regions']
    var = ann['variable']
    print(f"chain {cid}: full len={len(seq)}, variable idx {var}")
    vseq = seq[var[0]:var[1]]
    print(f"  variable seq ({len(vseq)}): {vseq}")
    for k in order:
        st, en = regs[k]
        print(f"  {k:10s} full-seq idx {st:3d}-{en-1:3d}  var-rel idx {st-var[0]:3d}-{en-1-var[0]:3d}  {seq[st:en]}")
