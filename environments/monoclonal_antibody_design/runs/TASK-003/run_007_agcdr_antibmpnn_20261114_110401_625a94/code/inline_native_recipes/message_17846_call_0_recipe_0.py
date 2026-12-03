import glob
aa3to1 = {'ALA':'A','ARG':'R','ASN':'N','ASP':'D','CYS':'C','GLN':'Q','GLU':'E','GLY':'G','HIS':'H','ILE':'I','LEU':'L','LYS':'K','MET':'M','PHE':'F','PRO':'P','SER':'S','THR':'T','TRP':'W','TYR':'Y','VAL':'V'}
for p in sorted(glob.glob('boltz_results_1/predictions/**/*.pdb', recursive=True))[:3]:
    chains = {}
    for line in open(p):
        if line.startswith('ATOM') and line[17:20].strip() in aa3to1:
            ch = line[21]
            chains.setdefault(ch, 0)
            chains[ch] += 0 if (ch, int(line[22:26])) in [(c, int(line[22:26])) for c in chains] else 0
    # simpler count
    seen = set(); counts = {}
    for line in open(p):
        if line.startswith('ATOM'):
            k = (line[21], int(line[22:26]))
            if k not in seen:
                seen.add(k); counts[line[21]] = counts.get(line[21], 0) + 1
    print(p, counts)
