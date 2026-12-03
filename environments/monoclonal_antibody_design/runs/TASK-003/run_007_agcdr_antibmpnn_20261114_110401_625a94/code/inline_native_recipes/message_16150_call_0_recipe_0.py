# Scan supplementary text for H965 sequences and Table 4 content
txts = {i: open(f'moesm{i}.txt').read() for i in [1,2,3]}
for i, t in txts.items():
    for kw in ['H965', 'CDR-H3', 'Supplementary Table 4', 'Table S4', 'SEQ', 'DVLTQ', 'EVQLL']:
        n = t.count(kw)
        if n: print(f'moesm{i}: {kw!r} x{n}')
