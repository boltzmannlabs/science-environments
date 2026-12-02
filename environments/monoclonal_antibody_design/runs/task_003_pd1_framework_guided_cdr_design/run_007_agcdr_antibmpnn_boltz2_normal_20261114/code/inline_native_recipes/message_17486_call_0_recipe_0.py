import zipfile
z = zipfile.ZipFile('agcdr_backbones.zip')
names = z.namelist()
print(len(names), 'members')
data = z.read('agcdr_bb_19.pdb').decode()
lines = [l for l in data.splitlines() if l.startswith('ATOM')]
print('atoms:', len(lines))
print(lines[0]); print(lines[-1])
chains = {}
for l in lines: chains.setdefault(l[21], 0); chains[l[21]] += 1
print('chains:', chains)
# first residues
seen=set()
for l in lines:
    ch = l[21]
    if ch not in seen:
        seen.add(ch); print(ch, 'first:', l[17:26])
