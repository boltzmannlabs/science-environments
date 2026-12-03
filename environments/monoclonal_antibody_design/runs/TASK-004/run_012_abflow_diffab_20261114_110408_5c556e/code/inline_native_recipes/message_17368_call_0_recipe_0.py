# refresh checksum manifest including report.md, then verify bundle integrity
import hashlib, os
from pathlib import Path
bundle = Path('.')
manifest = {}
for p in sorted(bundle.rglob('*')):
    if p.is_file() and p.name != 'CHECKSUMS.sha256':
        h = hashlib.sha256(p.read_bytes()).hexdigest()
        manifest[str(p)] = h
with open('CHECKSUMS.sha256','w') as f:
    for k,v in manifest.items():
        f.write(f'{v}  {k}\n')
# verify
ok = 0
for line in open('CHECKSUMS.sha256'):
    h, name = line.split()
    name = name.strip()
    if hashlib.sha256(Path(name).read_bytes()).hexdigest() == h:
        ok += 1
    else:
        print('MISMATCH', name)
print(f'verified {ok}/{len(manifest)} files')
print('report.md present:', Path('report.md').is_file())
