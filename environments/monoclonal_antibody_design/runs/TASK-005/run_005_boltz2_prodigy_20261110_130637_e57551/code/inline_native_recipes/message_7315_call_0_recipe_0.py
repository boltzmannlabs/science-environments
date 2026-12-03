
import re
from collections import defaultdict

# Parse 7KEW, extract sequences per chain using 3-letter resName (cols 18-20) and resSeq (23-27)
three_to_one = {
 'ALA':'A','ARG':'R','ASN':'N','ASP':'D','CYS':'C','GLN':'Q','GLU':'E','GLY':'G',
 'HIS':'H','ILE':'I','LEU':'L','LYS':'K','MET':'M','PHE':'F','PRO':'P','SER':'S',
 'THR':'T','TRP':'W','TYR':'Y','VAL':'V'
}
chains = defaultdict(list)
with open('/home/boltzmann10/.sci/cache/scratch/7kew.pdb') as f:
    for line in f:
        if line.startswith(('ATOM','HETATM')):
            chain = line[21]
            resname = line[17:20].strip()
            resseq = line[22:26].strip()
            if chain in 'GJ' and resname in three_to_one:
                chains[chain].append((resseq, resname))

for ch in 'GJ':
    seqs = chains[ch]
    # dedupe by resseq, keep first
    seen = {}
    for rs, rn in seqs:
        if rs not in seen:
            seen[rs] = rn
    # sort by int resseq where possible
    ordered = sorted(seen.items(), key=lambda x: int(x[0]) if x[0].isdigit() else 0)
    seq = ''.join(three_to_one[rn] for _, rn in ordered)
    print(f"Chain {ch}: {len(ordered)} residues, seq={seq}")
