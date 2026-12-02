import urllib.request
for u in ['https://pypi.org/pypi/ppiref/json','https://pypi.org/pypi/ialign/json','https://pypi.org/pypi/foldseek/json']:
 try:
  r=urllib.request.urlopen(u,timeout=20); print(u,r.status); print(r.read(500).decode())
 except Exception as e: print(u,e)
