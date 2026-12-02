
import re
with open('/home/boltzmann10/.sci/cache/scratch/lgals3bp.xml') as f:
    xml = f.read()

# Extract features with their positions
features = re.findall(r'<feature ([^>]*)>(.*?)</feature>', xml, re.DOTALL)
for attrs, body in features:
    ftype = re.search(r'type="([^"]*)"', attrs)
    if not ftype: continue
    t = ftype.group(1)
    if t in ('signal peptide','chain','domain','glycosylation site'):
        desc = re.search(r'description="([^"]*)"', attrs)
        # positions: <position> or <range><begin><position>
        positions = re.findall(r'<position>\s*(\d+)\s*</position>', body)
        ranges = re.findall(r'<range>\s*<begin>\s*<position>\s*(\d+)\s*</position>\s*</begin>\s*<end>\s*<position>\s*(\d+)\s*</position>\s*</end>\s*</range>', body)
        loc = ', '.join(positions) if positions else ''
        if ranges:
            loc += ' ranges:' + '; '.join(f"{a}-{b}" for a,b in ranges)
        print(f"{t:20s} | {desc.group(1) if desc else '':40s} | {loc}")
