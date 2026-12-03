from pathlib import Path

SCRATCH = Path('/home/boltzmann10/.sci/cache/scratch/tslp_igdesign')
one2three = {'A':'ALA','R':'ARG','N':'ASN','D':'ASP','C':'CYS','Q':'GLN','E':'GLU','G':'GLY',
             'H':'HIS','I':'ILE','L':'LEU','K':'LYS','M':'MET','F':'PHE','P':'PRO','S':'SER',
             'T':'THR','W':'TRP','Y':'TYR','V':'VAL'}
three2one = {v: k for k, v in one2three.items()}

pdb = SCRATCH / '5J13_igdesign_platform.pdb'
lines = pdb.read_text().splitlines()

# derive per-chain sequences from ATOM records (already verified: A=VL108, B=VH122, C=ag109)
seqs, order = {}, []
seen = set()
for l in lines:
    if l.startswith('ATOM') and l[21] in 'ABC' and (l[21], l[22:27]) not in seen:
        seen.add((l[21], l[22:27]))
        if not order or order[-1] != l[21]:
            order.append(l[21])
        seqs.setdefault(l[21], []).append(three2one[l[17:20].strip()])
seqs = {ch: ''.join(s) for ch, s in seqs.items()}
print('chains in file order:', order, {ch: len(s) for ch, s in seqs.items()})

# build SEQRES records, 13 residues per line
seqres = []
for i, ch in enumerate(order, 1):
    s = seqs[ch]
    for j in range(0, len(s), 13):
        chunk = s[j:j+13]
        res = ''.join(one2three[c].rjust(4) for c in chunk)
        seqres.append(f'SEQRES {i:3d} {ch} {len(s):4d}  {res}')

new = seqres + lines
outp = SCRATCH / '5J13_igdesign_platform_seqres.pdb'
outp.write_text('\n'.join(new) + '\n')
print('SEQRES records:', len(seqres))
for r in seqres[:6]: print(r)
print('written', outp)
