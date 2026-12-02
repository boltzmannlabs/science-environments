# Parse 4ZQK: chains, PD-1 ECD construct range, PD-L1 interface residues
aa3to1 = {'ALA':'A','ARG':'R','ASN':'N','ASP':'D','CYS':'C','GLN':'Q','GLU':'E','GLY':'G','HIS':'H','ILE':'I','LEU':'L','LYS':'K','MET':'M','PHE':'F','PRO':'P','SER':'S','THR':'T','TRP':'W','TYR':'Y','VAL':'V'}
chains = {}
order = []
for line in open('4zqk.pdb'):
    if line.startswith(('ATOM','HETATM')) and line[13:15]=='CA':
        ch, resn, resi = line[21], line[17:20].strip(), int(line[22:26])
        if resn not in aa3to1: continue
        if ch not in chains: chains[ch] = []; order.append(ch)
        if not chains[ch] or chains[ch][-1][0] != resi:
            chains[ch].append((resi, aa3to1[resn]))
for ch in order:
    seq = ''.join(r for _, r in chains[ch])
    print(f'chain {ch}: {chains[ch][0][0]}-{chains[ch][-1][0]} len={len(seq)}')
    print(seq)
# SEQRES / DBREF for construct mapping
for line in open('4zqk.pdb'):
    if line.startswith('DBREF'):
        print(line.rstrip())
