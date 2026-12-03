import re
xml = open('/home/boltzmann10/.sci/cache/scratch/pmc_efetch.xml').read()
tables = re.findall(r'<table-wrap[^>]*>.*?</table-wrap>', xml, re.S)
t = tables[0]
rows = re.findall(r'<tr[^>]*>(.*?)</tr>', t, re.S)
out = []
for r in rows:
    cells = re.findall(r'<t[dh][^>]*>(.*?)</t[dh]>', r, re.S)
    cells = [re.sub(r'<[^>]+>', '', c).strip() for c in cells]
    out.append(cells)
    print(' | '.join(cells))
