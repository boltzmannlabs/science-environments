import warnings; warnings.filterwarnings('ignore')
from igdesign.data.structure_analysis import annotate_chain
from Bio.SeqUtils import seq1
from Bio.PDB import PDBParser

# Parse staged complex: residue order as PDBParserAnnotator would see them
three2one = {'ALA':'A','ARG':'R','ASN':'N','ASP':'D','CYS':'C','GLN':'Q','GLU':'E','GLY':'G','HIS':'H','ILE':'I','LEU':'L','LYS':'K','MET':'M','PHE':'F','PRO':'P','SER':'S','THR':'T','TRP':'W','TYR':'Y','VAL':'V'}
seqs = {}
for line in open('stage/5i5k_HLB.pdb'):
    if line.startswith('ATOM'):
        ch = line[21]; resn = line[17:20].strip()
        if resn not in three2one: continue
        key = (ch, line[22:27])
        if key not in seqs.setdefault(ch, {}):
            seqs[ch][key] = resn

def chain_seq(ch):
    items = list(seqs[ch].items())
    return ''.join(three2one[v] for v in items.values()), items

for ch in ['H','L']:
    s, items = chain_seq(ch)
    ann = annotate_chain(s)["aa_regions"]
    ann = {k.split("_")[1]: v for k, v in ann.items()}
    print(f"CHAIN {ch}: parsed len {len(s)}")
    for k in ['fwr1','cdr1','fwr2','cdr2','fwr3','cdr3','fwr4']:
        print(f"  {k}: {ann[k][0]}-{ann[k][1]-1} (0-based, len {ann[k][1]-ann[k][0]})")
    if ch == 'H':
        for k in ['cdr1','cdr2','cdr3']:
            a,b = ann[k]; print(f"  H{k} seq: {s[a:b]}")
        print("  full annotated domain:", s[ann['fwr1'][0]:ann['fwr4'][1]])
