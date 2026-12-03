from sci_tools import terminal
import re, json
# Parse the XML to plain text
xml = open('/home/boltzmann10/.sci/cache/scratch/pmc_efetch.xml').read()
# strip tags crudely but keep table structure markers
text = re.sub(r'<table[^>]*>', '\n[TABLE]', xml)
text = re.sub(r'</table>', '[/TABLE]\n', text)
text = re.sub(r'<tr[^>]*>', '\nROW|', text)
text = re.sub(r'</t[dh]>', ' | ', text)
text = re.sub(r'<[^>]+>', '', text)
text = re.sub(r'\n{3,}', '\n\n', text)
open('/home/boltzmann10/.sci/cache/scratch/pmc_text.txt','w').write(text)
print(len(text))
# Find key phrases
for kw in ['IGHV3-23','IGKV1-5','H965','D12','framework','PD-1','ligand-binding']:
    idxs = [m.start() for m in re.finditer(re.escape(kw), text)]
    print(kw, len(idxs))
