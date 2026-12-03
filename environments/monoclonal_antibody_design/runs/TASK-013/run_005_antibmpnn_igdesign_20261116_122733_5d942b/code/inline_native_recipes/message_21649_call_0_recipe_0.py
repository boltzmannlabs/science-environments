import warnings; warnings.filterwarnings('ignore')
from igdesign.data.structure_analysis import annotate_chain
from collections import OrderedDict
three2one = {'ALA':'A','ARG':'R','ASN':'N','ASP':'D','CYS':'C','GLN':'Q','GLU':'E','GLY':'G','HIS':'H','ILE':'I','LEU':'L','LYS':'K','MET':'M','PHE':'F','PRO':'P','SER':'S','THR':'T','TRP':'W','TYR':'Y','VAL':'V'}
chains = OrderedDict()
for line in open('stage/5i5k_HLB.pdb'):
    if line.startswith('ATOM'):
        ch = line[21]; resn = line[17:20].strip()
        if resn not in three2one: continue
        key = (ch, line[22:27].strip())
        chains.setdefault(ch, OrderedDict())[key] = resn
for ch in ['H','L']:
    items = list(chains[ch].items())
    s = ''.join(three2one[v] for k,v in items)
    ann = annotate_chain(s)["aa_regions"]
    ann = {k.split("_")[1]: v for k, v in ann.items()}
    print(f"CHAIN {ch}: parsed len {len(s)}")
    for k in ['fwr1','cdr1','fwr2','cdr2','fwr3','cdr3','fwr4']:
        a,b = ann[k]; print(f"  {k}: {a}-{b-1} (0-based, len {b-a})")
    for k in ['cdr1','cdr2','cdr3']:
        a,b = ann[k]; print(f"  {ch}{k}: {s[a:b]}")
    a,b = ann['fwr1'][0], ann['fwr4'][1]
    print("  domain:", s[a:b])
    print()
