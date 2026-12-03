import re
xml=open('/home/boltzmann10/.sci/cache/scratch/pmc_efetch.xml').read()
# look for supplementary material section and any long sequence strings
supp=re.findall(r'<supplementary-material[^>]*>.*?</supplementary-material>', xml, re.S)
print("supp sections:", len(supp))
for s in supp[:5]:
    print(re.sub(r'<[^>]+>',' ',s)[:300]); print('---')
# search for H965 sequence-like strings
for m in re.finditer(r'EVQL', xml):
    print('EVQL at', m.start(), re.sub(r'<[^>]+>','',xml[m.start()-200:m.start()+200])[:300])
    print('===')
