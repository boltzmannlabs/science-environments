
import re
with open('/home/boltzmann10/.sci/cache/scratch/lgals3bp.xml') as f:
    xml = f.read()

features = re.findall(r'<feature ([^>]*)>(.*?)</feature>', xml, re.DOTALL)
for attrs, body in features:
    ftype = re.search(r'type="([^"]*)"', attrs)
    if not ftype: continue
    t = ftype.group(1)
    if t in ('signal peptide','chain','domain','glycosylation site','disulfide bond'):
        desc = re.search(r'description="([^"]*)"', attrs)
        # single position
        positions = re.findall(r'<position position="(\d+)"/>', body)
        # range
        ranges = re.findall(r'<begin position="(\d+)"/>\s*<end position="(\d+)"/>', body)
        loc = ', '.join(positions) if positions else ''
        if ranges:
            loc += ' ' + '; '.join(f"{a}-{b}" for a,b in ranges)
        d = desc.group(1) if desc else ''
        if t in ('domain','signal peptide','chain') or 'glycosylation' in t:
            print(f"{t:20s} | {d:45s} | {loc}")
