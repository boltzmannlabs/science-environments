import urllib.request
u='https://www.ncbi.nlm.nih.gov/pmc/utils/oa/oa.fcgi?id=PMC12815924'
print(urllib.request.urlopen(u,timeout=60).read().decode())