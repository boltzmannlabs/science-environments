# Build ZIP of backbone-only Fv PDBs (drop antigen chain C), renumber chains A->H, B->L per submission; keep backbone atoms
import zipfile, os
zin = zipfile.ZipFile('/home/boltzmann10/.sci/workspace/outputs/agcdr_backbones.zip', 'w', zipfile.ZIP_DEFLATED)
n=0
for i in range(1, 21):
    src = f'generated_sample_{i}.pdb'
    lines_out = []
    for line in open(src):
        if not line.startswith('ATOM'): continue
        ch = line[21]
        if ch == 'C': continue  # drop antigen
        newch = 'H' if ch == 'A' else 'L'
        lines_out.append(line[:21] + newch + line[22:])
    # renumber per chain 1..n
    counters = {'H': 0, 'L': 0}
    fixed = []
    for line in lines_out:
        ch = line[21]
        counters[ch] += 1
        fixed.append(f"{line[:22]}{counters[ch]:4d}{line[26:]}")
    zin.writestr(f'agcdr_bb_{i:02d}.pdb', ''.join(fixed) + 'TER\nEND\n')
    n+=1
zin.close()
print('wrote', n, 'backbone PDBs (chains H/L, per-chain renumbered) -> agcdr_backbones.zip')
