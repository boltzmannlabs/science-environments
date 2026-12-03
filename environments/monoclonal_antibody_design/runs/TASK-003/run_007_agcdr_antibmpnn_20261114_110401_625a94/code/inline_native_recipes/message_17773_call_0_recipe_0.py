aa3to1 = {'ALA':'A','ARG':'R','ASN':'N','ASP':'D','CYS':'C','GLN':'Q','GLU':'E','GLY':'G','HIS':'H','ILE':'I','LEU':'L','LYS':'K','MET':'M','PHE':'F','PRO':'P','SER':'S','THR':'T','TRP':'W','TYR':'Y','VAL':'V'}
seqs = {}
for line in open('2_model_0.pdb'):
    if line.startswith('ATOM') and line[17:20].strip() in aa3to1:
        ch, resi = line[21], int(line[22:26])
        if (ch,resi) not in seqs:
            seqs[(ch,resi)] = aa3to1[line[17:20].strip()]
order = []
for (ch, resi) in sorted(seqs, key=lambda k: (k[0], k[1])):
    if not order or order[-1][0] != ch: order.append([ch, ''])
    order[-1][1] += seqs[(ch,resi)]
for ch, s in order:
    print(ch, len(s)); print(s[:60], '...')
# check if chain A contains all three (PD-1+VH+VL concatenated numbering)
