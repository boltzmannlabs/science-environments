import json
chains = json.load(open('/home/boltzmann10/.sci/cache/scratch/6u6u_chains.json'))
print("chains:", {k: len(v) for k, v in chains.items()})
# inspect 6u6u ATOM numbering for chains H, L, R
seen = {}
for line in open('/home/boltzmann10/.sci/cache/scratch/6u6u.pdb'):
    if line.startswith(('ATOM', 'HETATM')) and line[12:16].strip() == 'CA':
        ch = line[21]
        resi = line[22:27]  # resSeq + iCode
        seen.setdefault(ch, []).append(resi.strip())
for ch in ['H', 'L', 'R']:
    if ch in seen:
        n = seen[ch]
        print(f"chain {ch}: {len(n)} CA resolved, first={n[0]}, last={n[-1]}, sample={n[:5]}")
try:
    import Bio
    print("biopython:", Bio.__version__)
except ImportError:
    print("biopython: NOT in igdesign env")
