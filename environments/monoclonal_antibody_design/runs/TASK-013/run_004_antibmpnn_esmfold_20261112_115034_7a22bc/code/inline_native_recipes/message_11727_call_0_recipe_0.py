# Extract chains H, L, A from 5I5K into a new PDB file for AntiBMPNN
keep_chains = {'H', 'L', 'A'}
out_lines = []
with open('/home/boltzmann10/.sci/cache/scratch/5I5K.pdb') as f:
    for line in f:
        if line.startswith('ATOM') or line.startswith('TER'):
            chain = line[21]
            if chain in keep_chains:
                out_lines.append(line)
        elif line.startswith('END'):
            pass
        # Skip other lines (HEADER, etc.) - keep only ATOM/TER
out_path = '/home/boltzmann10/.sci/cache/scratch/eculizumab_c5_complex.pdb'
with open(out_path, 'w') as f:
    f.writelines(out_lines)
    f.write('END\n')
print(f"Written {out_path}")
print(f"Total lines: {len(out_lines)}")
# Count atoms per chain
from collections import Counter
c = Counter()
for l in out_lines:
    if l.startswith('ATOM'):
        c[l[21]] += 1
print("Atoms per chain:", dict(c))
