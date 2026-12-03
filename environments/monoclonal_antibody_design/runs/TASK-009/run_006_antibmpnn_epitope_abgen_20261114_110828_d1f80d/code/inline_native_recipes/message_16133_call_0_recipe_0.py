import xml.etree.ElementTree as ET
ns={'u':'http://uniprot.org/uniprot'}
t=ET.parse('trem2.xml'); r=t.getroot()
e=r.find('u:entry',ns)
seq=e.find('u:sequence',ns).text
ln=e.find('u:sequence',ns).get('length')
print("length",ln)
for f in e.findall('u:feature',ns):
    typ=f.get('type'); desc=f.get('description','')
    loc=f.find('u:location',ns)
    b=loc.find('u:begin',ns); en=loc.find('u:end',ns); pos=loc.find('u:position',ns)
    rng=f"{b.get('position') if b is not None else ''}-{en.get('position') if en is not None else ''}" if (b is not None or en is not None) else (pos.get('position') if pos is not None else '?')
    print(f"{typ:28s} {rng:>10s} {desc[:60]}")
