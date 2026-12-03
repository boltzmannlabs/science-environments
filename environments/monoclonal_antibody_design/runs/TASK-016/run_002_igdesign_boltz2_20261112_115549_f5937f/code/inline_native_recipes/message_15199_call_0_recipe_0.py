from pathlib import Path

SCRATCH = Path('/home/boltzmann10/.sci/cache/scratch/tslp_igdesign')
one2three = {'A':'ALA','R':'ARG','N':'ASN','D':'ASP','C':'CYS','Q':'GLN','E':'GLU','G':'GLY',
             'H':'HIS','I':'ILE','L':'LEU','K':'LYS','M':'MET','F':'PHE','P':'PRO','S':'SER',
             'T':'THR','W':'TRP','Y':'TYR','V':'VAL'}
three2one = {v: k for k, v in one2three.items()}

lines = (SCRATCH / '5J13_igdesign_platform.pdb').read_text().splitlines()
seqs, order, seen = {}, [], set()
for l in lines:
    if l.startswith('ATOM') and l[21] in 'ABC' and (l[21], l[22:27]) not in seen:
        seen.add((l[21], l[22:27]))
        if not order or order[-1] != l[21]:
            order.append(l[21])
        seqs.setdefault(l[21], []).append(three2one[l[17:20].strip()])
seqs = {ch: ''.join(s) for ch, s in seqs.items()}

seqres = []
for ch in order:                      # serNum restarts at 1 for each chain
    s = seqs[ch]
    for j, k in enumerate(range(0, len(s), 13), 1):
        chunk = s[k:k+13]
        res = ''.join(one2three[c].rjust(4) for c in chunk)
        seqres.append(f'SEQRES {j:3d} {ch} {len(s):4d}  {res}')

outp = SCRATCH / '5J13_igdesign_platform_seqres.pdb'
outp.write_text('\n'.join(seqres + lines) + '\n')
print('SEQRES lines:', len(seqres), '| first per chain:',
      [seqres[i] for i in [0, 9, 18]][:3][0][:30], '...')
# show first line of each chain block
starts = [r for idx, r in enumerate(seqres) if r[11] != seqres[idx-1][11] or idx == 0]
for r in starts: print(r[:40])
print('written', outp)
