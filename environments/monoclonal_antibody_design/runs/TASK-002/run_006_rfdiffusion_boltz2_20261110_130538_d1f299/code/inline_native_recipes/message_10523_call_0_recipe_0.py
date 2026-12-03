import urllib.request,re
u='https://pmc.ncbi.nlm.nih.gov/articles/PMC13366713/'
t=urllib.request.urlopen(u,timeout=60).read().decode('utf-8','ignore')
for m in re.finditer('supplement',t,re.I):
 s=t[max(0,m.start()-300):m.start()+500]
 if 'xlsx' in s or 'NIHMS' in s or 'Supplement' in s: print(s[:800].replace('\n',' ')[:800])
