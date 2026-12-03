import re, html
t = open('pb_vbm.html', encoding='utf-8', errors='replace').read()
# look for sequence-looking stretches and key labels
labels = ['Sequence','VH','VL','linker','pLDDT','ProteinMPNN','Molecular','Isoelectric','EGFR','scFv','Target']
for lab in labels:
    idxs = [m.start() for m in re.finditer(re.escape(lab), t)][:3]
    print(lab, len(idxs) if idxs else 0, idxs[:3])
# find long amino-acid strings
seqs = re.findall(r'[ACDEFGHIKLMNPQRSTVWY]{40,}', t)
print('long AA strings:', len(seqs))
for s in seqs[:6]: print(len(s), s[:80])
