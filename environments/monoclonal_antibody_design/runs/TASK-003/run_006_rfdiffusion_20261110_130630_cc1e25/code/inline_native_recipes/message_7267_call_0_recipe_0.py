import re
xml = open('/home/boltzmann10/.sci/cache/scratch/pmc_efetch.xml').read()
# Find all tables with their captions
tables = re.findall(r'<table-wrap[^>]*>.*?</table-wrap>', xml, re.S)
print("num tables:", len(tables))
for i, t in enumerate(tables):
    cap = re.search(r'<caption>.*?<p[^>]*>(.*?)</p>', t, re.S)
    captext = re.sub(r'<[^>]+>', '', cap.group(1)) if cap else 'NO CAP'
    print(i, captext[:120])
