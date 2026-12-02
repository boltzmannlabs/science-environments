import re
chains = {}
with open('5J13.pdb') as f:
    for line in f:
        if line.startswith('ATOM') or line.startswith('HETATM'):
            ci = line[21]
            resn = line[17:20].strip()
            if resn in ('UNL','WAT','HOH','SO4','PO4','NA','CL'): continue
            rnum = int(line[22:26])
            if ci not in chains: chains[ci] = [rnum, rnum, resn]
            else:
                chains[ci][0] = min(chains[ci][0], rnum)
                chains[ci][1] = max(chains[ci][1], rnum)
for ci, (lo, hi, resn) in sorted(chains.items()):
    print(f"chain {ci}: residues {lo}-{hi} ({hi-lo+1} residues)")
# SEQRES
with open('5J13.pdb') as f:
    text = f.read()
for m in re.finditer(r'SEQRES\s+([A-Z])\s+(\w+)\s+(\d+)\s+(.*)', text):
    print(m.group(1), m.group(2), m.group(3))
