import zipfile
zin = zipfile.ZipFile('/home/boltzmann10/.sci/workspace/outputs/agcdr_backbones.zip', 'w', zipfile.ZIP_DEFLATED)
for i in range(1, 21):
    src = f'generated_sample_{i}.pdb'
    lines_out = []
    prev_res = {}
    counters = {'H': 0, 'L': 0}
    for line in open(src):
        if not line.startswith('ATOM'): continue
        ch = line[21]
        if ch == 'C': continue
        newch = 'H' if ch == 'A' else 'L'
        resi = int(line[22:26])
        if prev_res.get(newch) != resi:
            counters[newch] += 1
            prev_res[newch] = resi
        lines_out.append(line[:21] + newch + line[22:22] + f"{counters[newch]:4d}" + line[26:])
    zin.writestr(f'agcdr_bb_{i:02d}.pdb', ''.join(lines_out) + 'TER\nEND\n')
zin.close()
# verify
z = zipfile.ZipFile('/home/boltzmann10/.sci/workspace/outputs/agcdr_backbones.zip')
d = z.read('agcdr_bb_19.pdb').decode().splitlines()
res = {'H': set(), 'L': set()}
for l in d:
    if l.startswith('ATOM'): res[l[21]].add(int(l[22:26]))
print('residues H:', len(res['H']), 'L:', len(res['L']))
print('members:', len(z.namelist()))
